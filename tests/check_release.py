"""Run from a local copy with Python 3.10+ and no external packages."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DL = ROOT / 'downloads'
BASIC = 'teacher-sen-dev.zip'
GEMINI = 'teacher-sen-dev-gemini.zip'
CHAT = 'teacher-sen-dev-chat.txt'
GUIDE = '설치와-호환성-v0.26.md'
ALL = 'teacher-sen-dev-all.zip'
FILES = {BASIC, GEMINI, CHAT, GUIDE, ALL}


def require(test, message):
    if not test:
        raise SystemExit('FAIL ' + str(message))


def read_zip(name):
    with ZipFile(DL / name) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), name)
        for path in names:
            p = PurePosixPath(path)
            require('..' not in p.parts and not p.is_absolute() and '\\' not in path and ':' not in path, path)
        return {p: z.read(p) for p in names}


require({p.name for p in DL.iterdir()} == FILES | {'SHA256SUMS.txt'}, 'download list')
sums = (DL / 'SHA256SUMS.txt').read_text('utf-8').splitlines()
expected = {hashlib.sha256((DL / f).read_bytes()).hexdigest() + '  ' + f for f in FILES}
require(len(sums) == len(FILES) and set(sums) == expected, 'SHA-256')
require(hashlib.sha256((DL / ALL).read_bytes()).hexdigest() ==
        'b233e018d3464547702ecc11dba4cf8f6d51180343381dc059da76c848bdb4fe', ALL)
bundle = read_zip(ALL)
require(set(bundle) == (FILES - {ALL}) | {
    'checklist-v0.26.json', 'checklist-v0.26.md', 'TASK.template.md',
    'SAFETY_CHECKLIST.template.json', 'SAFETY_CHECKLIST.template.md', 'LICENSE', 'NOTICE.md'}, 'bundle')
for name in FILES - {ALL}:
    require(bundle[name] == (DL / name).read_bytes(), name)
bank = json.loads(bundle['checklist-v0.26.json'])
require(bank['version'] == '0.26' and len(bank['groups']) == 18, 'version and groups')
require(sum(len(g['items']) for g in bank['groups']) == 250, 'questions')
require(len(bank['sources']) == 174 and len(bank['review_cases']) == 263 and len(bank['field_cases']) == 52, 'sources or cases')
skill = {p.relative_to(ROOT).as_posix(): p.read_bytes()
         for p in (ROOT / 'teacher-sen-dev').rglob('*') if p.is_file()}
require(len(skill) == 46 and skill == read_zip(BASIC), 'basic ZIP or skill directory')
require({f'teacher-sen-dev/{k}': v for k, v in read_zip(GEMINI).items()} == skill, 'Gemini ZIP')
print('OK 5 downloads, SHA-256, 11 bundle entries, 46 matching skill files, 250 questions')


license_text = (ROOT / 'LICENSE').read_bytes()
author = 'AX시대 교사 개발자를 위한 문제 해결 안내서'
project = 'AX시대 교사 개발자를 위한 문제 해결 안내서 스킬'
require(('Copyright (c) 2026 ' + author).encode() in license_text, 'MIT credit')
require(license_text == bundle['LICENSE'] == skill['teacher-sen-dev/LICENSE.md'], 'license mismatch')
require(bundle[CHAT].endswith(license_text), 'TXT license')
for file in ('README.md', 'NOTICE.md', 'docs/release-v0.26.md',
             'teacher-sen-dev/SKILL.md', 'downloads/' + CHAT, 'downloads/' + GUIDE):
    body = (ROOT / file).read_text('utf-8')
    require(all(x in body for x in (project, author, 'v0.26 정식판', 'MIT')), file)
require(all(not (ROOT / f).exists() for f in ('index.html', '.nojekyll')), 'Pages deferred')
readme = (ROOT / 'README.md').read_text('utf-8')
require(all('](downloads/' + name + ')' in readme for name in FILES), 'README downloads')
guide = (ROOT / 'INSTALL.md').read_text('utf-8')
start = (ROOT / 'docs/start.md').read_text('utf-8')
prompts = re.findall(r'```text\n(.*?)\n```', readme, re.S)
require(len(prompts) >= 5, 'install, verify, first use, update and chat prompts')
repo_url = 'https://github.com/imuzikr/teacher-sen-dev'
for prompt in (prompts[0], prompts[3]):
    require(prompt.splitlines()[0] == repo_url and 'INSTALL.md' in prompt, 'repository entry point')
    require('/releases/' not in prompt and '/tags/' not in prompt, 'independent of releases')
require('같은 커밋' in guide and '`main`' in guide, 'consistent sources')
version = 'v' + bank['version']
require(f'**현재 설치 버전 · {version} 정식판**' in readme, 'README install version')
require(f'지금은 {version} 정식판' in guide, 'INSTALL version')
require({BASIC,GEMINI,CHAT,ALL} == {'teacher-sen-dev.zip','teacher-sen-dev-gemini.zip',
        'teacher-sen-dev-chat.txt','teacher-sen-dev-all.zip'}, 'stable download names')
require(version in skill['teacher-sen-dev/SKILL.md'].decode().splitlines()[5], 'bank and skill version')
require(version in bundle[CHAT].decode().splitlines()[0], 'bank and chat version')
for file in (ROOT/'README.md', ROOT/'INSTALL.md', DL/GUIDE, *(ROOT/'docs').glob('*.md')):
    require(not re.search(r'teacher-sen-dev[\w.-]*-v[0-9.]+(?:-all)?\.(?:txt|zip)', file.read_text('utf-8')), file)
require(all('!/downloads/'+f in (ROOT/'.gitignore').read_text('utf-8') for f in (BASIC, GEMINI, ALL)), 'tracked ZIPs')
require(f'](downloads/{BASIC})' in guide and '](downloads/SHA256SUMS.txt)' in guide, 'ZIP and digest links')
for source in (readme, guide, start):
    require('/releases/download/' not in source and '/releases/latest' not in source, 'stale release download')
print('OK repository-first install and update, version and checksum links')
require('프로젝트' in prompts[0] and '덮어쓰지' in prompts[0], 'project install safety')
require('목록' in prompts[1] and '버전' in prompts[1], 'discovery check')
require('작업 기록' in prompts[3] and '업데이트' in prompts[3], 'safe update')
require('첨부' in prompts[4] and 'id="try-chat"' in readme, 'chat fallback')
require(BASIC in start and '제거' in start, 'local ZIP and removal help')
require(all(term in guide for term in ('백업', '복원', '영구 삭제', '권한', '버전', '확인값')), 'recovery guidance')
for tool in ('agents', 'claude', 'gemini'):
    path = f'.{tool}/skills/teacher-sen-dev/SKILL.md'
    require(path in guide and path in (DL / GUIDE).read_text('utf-8'), path)
print('OK install prompts, tool paths, chat fallback and recovery instructions')
require('GitHub Issues' in readme, 'feedback')
issue_dir = ROOT / '.github/ISSUE_TEMPLATE'
issue_url = repo_url + '/issues/new'
contributing = (ROOT / 'CONTRIBUTING.md').read_text('utf-8')
require(issue_url + '/choose' in readme and 'id="feedback"' in readme, 'beginner feedback')
for template in ('problem.md', 'suggestion.md'):
    form = (issue_dir / template).read_text('utf-8')
    name = re.search(r'^name: (.+)$', form, re.M).group(1)
    require(name in readme and issue_url + '?template=' + template in contributing, template)
    require('학생 정보' in form and '취약점' in form, 'public issue safety')
require('blank_issues_enabled: false' in (issue_dir / 'config.yml').read_text('utf-8'), 'template chooser')
require('SECURITY.md' in readme and 'SECURITY.md' in contributing, 'security help')
for label in ('버그', '기능 제안', '문서 개선', '법령·지침', '보안 개선', '현장 의견', '반영 완료'):
    require('|' + label + '|' in contributing, label)
pr = (ROOT / '.github/pull_request_template.md').read_text('utf-8')
require('관련 이슈' in pr and '확인한 내용' in pr and '학생 자료' in pr, 'PR template')
print('OK beginner guidance, 2 issue templates, 7 label descriptions and PR template')
print('OK MIT, author, stable, README downloads, Issues templates, no Pages')
count = 0
paths = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts}
for file in sorted(paths):
    p = ROOT / file
    require(not p.is_symlink(), file)
    require(p.suffix.lower() not in ('.pdf', '.xlsx', '.csv', '.pem', '.key', '.bak'), file)
    require(not p.name.startswith('.env') and p.name not in {
        'AGENTS.md', '인수인계.md', 'TASK.md', 'SAFETY_CHECKLIST.json', 'SAFETY_CHECKLIST.md'}, file)
    if p.suffix == '.zip':
        require(p.parent == DL and p.name in FILES, file)
    if p.suffix != '.md':
        continue
    links = re.findall(r'\]\(([^)]+)\)', p.read_text('utf-8'))
    for link in links:
        url = urlsplit(link)
        if url.scheme in ('https', 'http', 'mailto') or not url.path:
            continue
        dest = (p.parent / unquote(url.path)).resolve()
        require(ROOT in dest.parents and dest.relative_to(ROOT).as_posix() in paths, file + ' -> ' + link)
        if url.fragment:
            require(dest.read_text("utf-8").count('id="'+url.fragment+'"')==1, link)
        count += 1
print('OK', count, 'local links including all README downloads')

require(bank['status']=='정식판' and 'name: teacher-sen-dev' in skill['teacher-sen-dev/SKILL.md'].decode(), 'skill identity')
require(b'$teacher-sen-dev ' in skill['teacher-sen-dev/agents/openai.yaml'], 'invocation')
require(not (ROOT / 'sen-dev').exists() and 'sen-dev' in prompts[3].split('teacher-sen-dev')[-1], 'upgrade path')

require(bank["sources"]["1부"]["path"].endswith("(1222).pdf"), "latest part 1 PDF")
require(all(example["ask"].count("?")==1 for example in bank["short_examples"].values()), "one choice")
require(all(example["ask"] in bundle[CHAT].decode() for example in bank["short_examples"].values()), "chat choices")
require(all(not name.lower().endswith((".pdf",".hwp")) for name in bundle.keys() | skill.keys()), "no private sources")

writing=bank["short_examples"]["writing"]
require("수집·이용" in writing["impact"] and "동의" in writing["body"], "collection at first request")
require(all(a["text"] in bundle[CHAT].decode() for a in bank["followup_example"]), "follow-up and demo")
