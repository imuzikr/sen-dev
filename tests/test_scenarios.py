"""Offline reference model for teacher-sen-dev scenarios. No network, account, or secret access."""
import unittest
import threading
from concurrent.futures import ThreadPoolExecutor
from collections import Counter, defaultdict
from pathlib import Path
import json
import zipfile


class SignIn:
    """Synthetic time, per-account counters. Test numbers are not deployment defaults."""
    def __init__(self):
        self.failures = defaultdict(list)
        self.until = defaultdict(int)

    def check(self, user, t, valid=False, external=False):
        if external:
            return 'provider'
        if t < self.until[user]:
            return 'wait'
        if valid:
            self.recover(user)
            return 'ok'
        history = [x for x in self.failures[user] if t - x < 30] + [t]
        self.failures[user] = history
        if len(history) >= 3:
            self.until[user] = t + min(5 * (len(history) - 2), 10)
            return 'wait'
        return 'retry'

    def recover(self, user):
        self.failures.pop(user, None)
        self.until.pop(user, None)


class FakeClass:
    """Single shared state models atomic admission by multiple callers."""
    def __init__(self):
        self.lock = threading.Lock()
        self.calls = Counter()
        self.saves = Counter()
        self.busy = Counter()
        self.ids = {}
        self.active = set()
        self.stopped = False
        self.budget = 100
        self.alerts = 0
        self.totals = Counter()
        self.local_notes = []
        self.by_network = Counter()

    @staticmethod
    def can_read(student, owner):
        return bool(student) and student == owner

    def ask(self, user, job, t=0, verification='ok', enrolled=True, length=5,
            output=10, hold=False, source='web', network='shared-school'):
        with self.lock:
            if not user or not enrolled or verification != 'ok':
                result = 'denied'
            elif self.stopped:
                result = 'stopped'
            elif length > 100 or output > 50:
                result = 'size'
            elif (user, job) in self.ids:
                result = 'duplicate'
            elif self.busy[user] >= 1:
                result = 'busy'
            elif self.calls[user, 'short', t // 60] >= 3 or self.calls[user, 'day', t // 86400] >= 5:
                result = 'limit'
            elif self.budget < 1:
                result = 'budget'
            else:
                self.budget -= 1
                self.calls[user, 'short', t // 60] += 1
                self.calls[user, 'day', t // 86400] += 1
                self.ids[user, job] = source
                self.calls['mock'] += 1
                if hold:
                    self.active.add((user, job))
                    self.busy[user] += 1
                else:
                    self.saves[user, job] += 1
                result = 'accepted'
            self.by_network[network,result] += 1
            self.totals[result] += 1
            return result

    def finish(self, u, j):
        with self.lock:
            if (u, j) in self.active:
                self.active.remove((u,j))
                self.saves[u,j] += 1
                self.busy[u] -= 1

    def control(self, admin, stop, reviewed=False):
        with self.lock:
            if admin and (stop or (reviewed and self.budget > 0)):
                self.stopped = stop
                return True
            return False


class Tests(unittest.TestCase):
    def test_scenario_map(self):
        archive = Path(__file__).resolve().parents[1] / 'downloads' / 'teacher-sen-dev-v0.24-all.zip'
        with zipfile.ZipFile(archive) as package:
            cases = json.loads(package.read('checklist-v0.24.json'))['field_cases'][-7:]
        self.assertEqual(len(cases),7)
        self.assertTrue({'E06','J07','J14','J16','G23','H16','I12','L17','K14','K15'}
                        <= set().union(*(s['items'] for s in cases)))

    def test_login(self):
        a = SignIn()
        self.assertEqual([a.check('a',t) for t in (0,1,2)],['retry','retry','wait'])
        for t in (3,4,5,6):
            self.assertEqual(a.check('a',t),'wait')
        self.assertEqual(a.until['a'],7)
        self.assertEqual(a.check('b',4,True),'ok')
        self.assertEqual(a.check('a',7,True),'ok')
        for t in (10,11,12,17,27):
            a.check('a',t)
        self.assertEqual(a.until['a'],37)
        a.recover('a')
        self.assertEqual(a.check('a',28,True),'ok')
        self.assertEqual([a.check('c',t) for t in (0,1,31)],['retry']*3)
        self.assertEqual(a.check('external',0,external=True),'provider')
        self.assertNotIn('external',a.failures)

    def test_shared_network(self):
        api = FakeClass()
        jobs = [('same', i) for i in range(100)] + [('student'+str(i),1) for i in range(30)]
        with ThreadPoolExecutor(max_workers=8) as workers:
            result = list(workers.map(lambda x:api.ask(*x),jobs))
        self.assertEqual(result[100:],['accepted']*30)
        self.assertEqual(api.totals,Counter(accepted=33,limit=97))
        self.assertEqual(api.by_network['shared-school','accepted'],33)
        self.assertEqual(api.by_network['shared-school','limit'],97)
        self.assertEqual(api.ask('same',101,network='second-network'),'limit')
        self.assertEqual(api.calls['mock'],33)
        self.assertEqual(sum(api.saves.values()),33)
        print('shared class: 130 requests, 33 accepted including 30 normal, 97 rejected. Extra network switch denied, 33 mock calls')

    def test_duplicate_and_inflight(self):
        api=FakeClass()
        with ThreadPoolExecutor(max_workers=8) as workers:
            result=list(workers.map(lambda i:api.ask('a','one',hold=True,source=str(i)),range(20)))
        self.assertEqual(result.count('accepted'),1)
        self.assertEqual(result.count('duplicate'),19)
        self.assertEqual(api.ask('a','two'),'busy')
        api.finish('a','one')
        api.finish('a','one')
        self.assertEqual(api.ask('a','one',source='refresh'),'duplicate')
        self.assertEqual(api.calls['mock'],1)
        self.assertEqual(api.saves['a','one'],1)

    def test_boundary(self):
        api=FakeClass()
        for i in range(3):
            self.assertEqual(api.ask('a',i),'accepted')
        self.assertEqual(api.ask('a',3,59,source='new-tab'),'limit')
        self.assertEqual(api.ask('a',3,60),'accepted')
        self.assertEqual(api.ask('a',4,61),'accepted')
        self.assertEqual(api.ask('a',5,86399),'limit')
        self.assertEqual(api.ask('a',5,86400),'accepted')
        self.assertEqual(api.calls['mock'],6)

    def test_protected_paths(self):
        for provider in ('firebase','supabase'):
            api=FakeClass()
            for status in ('invalid','exhausted','missing'):
                self.assertEqual(api.ask('a',1,verification=status,source=provider),'denied')
            self.assertEqual(api.ask(None,1,source='direct'),'denied')
            self.assertEqual(api.ask('b',1,enrolled=False),'denied')
            self.assertFalse(api.can_read('a','b'))
            self.assertTrue(api.can_read('a','a'))
            self.assertEqual(api.ask('a',1,length=101),'size')
            self.assertEqual(api.ask('a',1,output=51),'size')
            self.assertEqual(api.calls['mock'],0)
            for i in range(3):
                self.assertEqual(api.ask('a',i,source=provider),'accepted')
            self.assertEqual(api.ask('a',3,source=provider),'limit')
            self.assertEqual(api.calls['mock'],3)

    def test_shared_signin_and_roles(self):
        auth=SignIn()
        for i in range(3):
            auth.check('a', i)
        self.assertEqual(auth.check('a',3),'wait')
        self.assertTrue(all(auth.check(str(i),3,True)=='ok' for i in range(30)))
        api=FakeClass()
        self.assertFalse(api.can_read('student1','student2'))
        self.assertFalse(api.can_read(None,None))
        self.assertFalse(api.control(False,True))
        self.assertEqual(api.ask('student1',1),'accepted')

    def test_pause(self):
        api=FakeClass()
        api.alerts += 1
        self.assertEqual(api.ask('a',1,hold=True),'accepted')
        self.assertFalse(api.control(False,True))
        self.assertTrue(api.control(True,True))
        api.finish('a',1)
        for job in ('queue','scheduled','retry','browser'):
            self.assertEqual(api.ask('a',job,source=job),'stopped')
        api.local_notes.append('practice')
        self.assertEqual(len(api.local_notes),1)
        self.assertEqual(api.calls['mock'],1)
        self.assertFalse(api.control(True,False))
        self.assertTrue(api.control(True,False,reviewed=True))
        self.assertEqual(api.ask('a',2),'accepted')

    def test_budget_race(self):
        api=FakeClass()
        api.budget=1
        with ThreadPoolExecutor(max_workers=8) as workers:
            result=list(workers.map(lambda i:api.ask(str(i),1),range(30)))
        self.assertEqual(result.count('budget'),29)
        self.assertEqual(api.calls['mock'],1)
        self.assertEqual(api.budget,0)


if __name__=='__main__':
    unittest.main(verbosity=2)
