# E. 로그인·참여 코드·세션 관리

참여 코드가 방을 찾는 용도인지 개인 자료에 접근하는 인증 수단인지에 따라 적용한다. 실제 코드는 요청하지 않는다. 학교 Google 계정은 E17~E20 중 해당하는 항목을 적용한다. 승인을 묻기 전에 교사가 정한 조건으로 제안한 기능이 실제 가능한지 확인한다. 서버가 무엇과 대조할 수 있는지, 그 결과로 무엇까지 알 수 있는지 설명한다. 근거가 없으면 해당 기능만 보류한다. E02~E08에서 입장과 발급 확인, 본인 확인, 권한을 나눈다. 자체 로그인은 E09·E15·E22~E24를 구분한다. 솔트·페퍼와 도구 설정은 내부 점검이며 교사에게 선택을 맡기지 않는다.

평가를 운영하면 [형성평가와 응시 관리](Q.md)에서 관련 문항만 고른다.

학생을 구분하거나 학급 가입을 제안하기 전에 [선택 전 점검](intent.md)에서 해당 사례를 먼저 확인한다.

### 로그인 실패가 반복될 때

“여러 번 틀리면 잠시 기다린 뒤 다시 시도할 수 있게 해요. 한 명 때문에 같은 교실의 다른 학생까지 막히지 않는지도 확인할게요.”

- 자체 로그인과 개인별 코드는 서버가 계정별 실패 횟수와 관찰 기간을 관리한다. 일정 횟수부터 대기 시간을 단계적으로 늘리되 최대 대기와 안전한 복구 방법을 둔다. 실패만으로 계정이 무기한 잠기지 않게 한다. 대기 안내와 오류 응답으로 가입 여부가 드러나는지 E09와 대조한다.
- 학교 계정 등 외부 로그인의 비밀번호는 해당 인증 서비스에서 확인한다. 앱이 제공자의 실패 횟수를 알고 있다고 단정하지 않는다. 제공자의 제한·복구 절차와 앱 자체의 요청 제한을 나눠 확인한다. 학교가 정할 정책이 남았을 때만 담당자에게 물을 내용을 짧게 정리한다.
- 공용 IP 주소 하나만으로 반 전체를 차단하지 않는다. 외부 서비스의 IP 기준 제한도 확인한다. 가상 시계로 대기 전·중·후, 정상 복구와 반복 잠금, 다른 학생의 정상 접속을 시험한다. 수치는 예시일 뿐이며 실제 계정으로 실패를 유도하지 않는다.

## E01 개인별 기록을 이어 갈 필요가 있나요?

권장 · 로그인 또는 참여 구상 · 설계 권고 · 확인 주체 교사

반 전체 집계나 일회성 참여로 충분한지 비교해 계정 필요성을 정합니다.

교사 판단 후보　학생이 다음 시간에도 자기 기록을 이어서 볼 수 있어야 하나요?

다음 시간에 이전 기록을 다시 볼 수 있게 해요. 같은 기기를 쓰는 다음 학생에게 앞사람 기록이 보이지 않게 해야 해요.

선택 예　다시 보기 / 이번 시간만 / 미정

근거　교사개발자 안내서 2부 8장 114~115쪽

## E02 참여 코드를 입력하면 어느 반의 어떤 자료를 보고 어떤 일을 할 수 있나요?

중요 · 참여 코드 사용 · 설계 권고 · 확인 주체 교사와 에이전트

반 입장, 기록에 붙일 표시, 제출자 본인 확인, 자료별 읽기·수정 권한을 구분합니다. 공용 비밀번호로는 참여만 허용합니다. 개인 코드 소지만으로 주인을 확인했다고 보지 않습니다. 로그인 후에도 담당 학급과 역할을 따로 확인합니다.

교사 판단 후보　학생이 참여 코드를 입력한 뒤 자기 기록도 볼 수 있어야 하나요?

학생마다 자기 결과를 확인할 수 있게 해요. 같은 코드를 쓰는 친구가 다른 사람의 결과를 보면 안 돼요.

선택 예　입장만 / 본인 기록도 보기 / 미정

근거　교사개발자 안내서 2부 8장 105쪽, 8장 107쪽, 8장 115쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## E03 학생에게 내려가는 코드나 예시 파일에 실제 참여 코드나 명단이 들어 있나요?

중요 · 비밀 참여 코드 · 기술 보안 · 확인 주체 에이전트

학생에게 보내는 파일·응답·예시에서 실제 코드, 발급 목록, 확인용 값, 변환 규칙과 명단이 노출되는지 살핍니다. 발견 위치만 보고합니다.

근거　교사개발자 안내서 2부 2장 21쪽, 8장 105쪽

## E04 매번 추측하기 어려운 코드를 만드나요?

중요 · 비밀 참여 코드 · 기술 보안 · 확인 주체 에이전트

학번에서 만든 번호나 짧은 규칙은 추측될 수 있습니다. 안내서의 무작위 영문 대문자·숫자 혼합 6자리 이상은 참여용 예시입니다. 개인 기록 접근에는 추측하기 어려운 별도 인증 수단, 시도 제한과 만료가 필요합니다.

근거　교사개발자 안내서 2부 8장 105쪽

## E05 참여 자격과 학급 일치를 서버에서 확인하나요?

중요 · 코드로 접근 허용 · 기술 보안 · 확인 주체 에이전트

발급 여부를 확인할 근거와 사용자를 연결한 근거를 따로 찾습니다. 가상 미발급·다른 반·다른 학생 코드로 제출·조회·수정할 때마다 서버가 검사하는지 봅니다. Google 로그인은 E20과 함께 시험합니다.

근거　교사개발자 안내서 2부 8장 105쪽, 8장 107쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## E06 실패가 누적되면 서버가 반복 시도를 제한하나요?

중요 · 반복 입력 가능 · 기술 보안 · 확인 주체 에이전트

자체 로그인·개인 코드와 외부 인증을 구분합니다. 실패를 세는 기간, 횟수, 대기·재시도·복구와 등록 여부가 드러나지 않는 안내를 확인합니다. 다른 사람이 계속 잠그는 위험과 유출된 유효 코드로 먼저 제출할 위험도 따로 봅니다. 운영 서비스에서 시도하지 않습니다.

근거　교사개발자 안내서 2부 8장 105쪽, 8장 108쪽 / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제5조 제6항 / [OWASP 로그인 실패 안내와 계정 보호](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) / [Supabase 인증 요청 제한](https://supabase.com/docs/guides/auth/rate-limits)

## E07 수업 종료나 유출 시 코드를 만료하거나 다시 발급할 수 있나요?

사용 전 · 재사용 코드 · 기술 보안 · 확인 주체 교사와 에이전트

만료·회수·재발급 뒤 이전 코드와 기존 접속의 권한을 거두는지 가상으로 시험합니다. 이미 대신 제출된 답은 자동 덮어쓰기를 막고 담당 교사가 확인해 다시 응시하도록 처리합니다.

교사 판단 후보　수업 종료 후에도 다시 참여할 수 있어야 하나요?

수업 뒤에도 복습할 수 있게 해요. 공유된 코드를 언제까지 쓸지 정해야 해요.

선택 예　수업 중만 / 정한 날까지 / 미정

근거　교사개발자 안내서 2부 8장 105쪽 / 교사개발자 안내서 3부 부록 G 67쪽

## E08 검증용 코드가 원문 그대로 저장되거나 로그에 남나요?

중요 · 인증용 코드 보관 · 기술 보안 · 확인 주체 에이전트

발급 확인이 필요하면 원문 대신 검증된 방식으로 만든 대조용 값만 서버에 분리 보관하고 열람을 제한합니다. 원문·서버 비밀값·규칙을 화면이나 로그에 남기지 않습니다. 연결 가능한 값도 보호합니다.

근거　교사개발자 안내서 2부 8장 105쪽 / [OWASP 비밀번호 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## E09 로그인 실패 안내가 계정 존재 여부를 드러내지 않고 교사 계정 보호가 충분한가요?

사용 전 · 학생·교사 계정 · 기술 보안 · 확인 주체 에이전트

가상 미등록 계정과 잘못된 비밀번호에 같은 안내가 나오는지 화면·서버 응답·상태 코드까지 대조합니다. 가입·재설정·복구도 검사합니다. 교사와 관리자, 배포·저장소·AI·결제 관리자는 개인별 계정 및 2단계 인증을 확인합니다.

교사에게 설명할 때　“등록되지 않은 이메일입니다”와 “비밀번호가 틀렸습니다”로 구분하면 누가 가입했는지 드러날 수 있어요. 두 경우 모두 “이메일 또는 비밀번호를 확인해 주세요.”라고 안내해요. 이메일 형식 오류와 빈칸은 정확히 알려 줘도 돼요. 외부 로그인 화면은 변경 가능 범위와 미확인을 구분한다.

근거　교사개발자 안내서 2부 8장 108쪽, 8장 118~119쪽 / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제5조 제4항, 제6조 제2항 / [한국인터넷진흥원 · 최근 사이버공격 대비 기업 보안강화 권고](https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=72207) 관리자·원격 접속 계정의 다중 인증 / [Supabase · 인증 앱 2단계 인증(TOTP)](https://supabase.com/docs/guides/auth/auth-mfa/totp) Supabase 사용 시 / [Firebase · 인증 앱 2단계 인증(Identity Platform)](https://firebase.google.com/docs/auth/web/totp-mfa) Firebase 사용 시 / [OWASP 로그인 실패 안내와 계정 보호](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

## E10 일정 시간 사용하지 않으면 보호된 화면과 세션이 만료되나요?

사용 전 · 로그인 유지·공용 기기 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

인증 설정의 유휴·최대 유지 기간을 확인합니다. 가상 세션에서 만료 후 다시 인증해야 하는지, 작성 중인 내용이 다음 이용자에게 남지 않는지 봅니다.

근거　[OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제6조 제4항

## E11 로그아웃하면 서버에서도 이전 인증으로 보호된 작업을 계속할 수 없나요?

중요 · 로그아웃 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 계정으로 로그아웃한 뒤 다른 탭에서 보호된 읽기·저장이 중단되는지 확인합니다. 외부 인증을 쓰면 앱 세션 종료, 토큰 갱신 차단과 기존 토큰의 남은 유효기간을 구분합니다.

근거　[OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## E12 로그아웃 뒤 뒤로 가기나 탭 복원으로 이전 학생 자료가 다시 보이나요?

중요 · 공용 브라우저 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

B07의 사용자 교체 시험에 뒤로 가기와 탭 복원을 추가합니다. 화면, 임시저장, 브라우저 캐시를 나눠 확인하고 가상 자료의 노출 여부만 기록합니다.

근거　[OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) / [OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

## E13 인증 토큰은 어디에 얼마나 오래 남으며 어떤 코드가 읽을 수 있나요?

중요 · 브라우저에 인증 상태 보관 · 기술 보안 · 확인 주체 에이전트

값을 열지 않고 쿠키, 웹 저장소와 메모리의 사용 위치, 만료·삭제 동작을 추적합니다. 장기 토큰이 스크립트에 노출되거나 기록에 남는 경로를 표시합니다.

근거　[OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## E14 계정을 정지하거나 인증 정보가 바뀌면 기존 접속도 회수할 수 있나요?

중요 · 계정 정지·비밀번호 변경·권한 회수 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 세션 두 개에서 관리자 회수 절차와 이전 접속의 읽기·쓰기 차단 시점을 확인합니다. 새 로그인만 막히는 경우 남은 접근 가능 시간을 보고합니다.

근거　[OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## E15 비밀번호를 평문으로 남기지 않고 비밀번호 전용 해시로 검증하나요?

중요 · 앱이 직접 비밀번호 관리 · 기술 보안 · 확인 주체 에이전트

먼저 학교가 허용한 계정·검증된 인증 서비스로 처리할 수 있는지 봅니다. 위임한 범위와 근거를 적습니다. 직접 관리 시 원문을 열람하지 않고 가입·검증·재설정·기록 경로와 라이브러리 설정을 E23·E24로 대조합니다.

근거　[OWASP 비밀번호 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제7조 / [OWASP 로그인 실패 안내와 계정 보호](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

## E16 인증 쿠키 보호와 사용자가 의도하지 않은 변경 요청 방지가 함께 적용되나요?

중요 · 쿠키로 인증 · 기술 보안 · 확인 주체 에이전트

쿠키 용도에 맞는 Secure·HttpOnly·SameSite 설정과 상태 변경 요청의 서버 측 CSRF 방어를 확인합니다. 쿠키 설정만으로 모든 보호가 적용됐다고 판단하지 않습니다.

근거　[OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) / [OWASP 요청 위조 방지 지침](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

## E17 요청한 OAuth 권한과 실제로 저장하는 프로필 정보가 필요한 최소 범위인가요?

중요 · Google 로그인 · 기술 보안 · 확인 주체 에이전트

요청 권한과 실제 반환·저장·표시·로그 항목을 비교합니다. 학교 프로필의 학번과 이름이 자동으로 제공되는지, 변경 가능한지 확인합니다. 표시 이름을 권한 근거로 쓰지 않고 불필요한 이메일·사진·명단 복제와 추가 권한을 줄입니다.

근거　[Google OAuth 2.0 정책 · 최소 권한](https://developers.google.com/identity/protocols/oauth2/policies) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제16조 / [Google 로그인과 계정 정보의 제공 범위](https://developers.google.com/identity/openid-connect/openid-connect) ID token fields / [Firebase · 프로필과 표시 이름 변경](https://firebase.google.com/docs/auth/web/manage-users) / [Firebase · Google 로그인과 최초 사용자 생성](https://firebase.google.com/docs/auth/web/google-signin)

## E18 학생 계정에서 해당 앱 접근이 허용되나요?

사용 전 · 학교 Google Workspace 계정 · 학교 확인 · 확인 주체 학교

승인된 관리자 설정이나 시험 결과를 먼저 봅니다. 18세 미만 계정은 허용되지 않은 외부 앱에 접근할 수 없으니 학교 관리자가 조직 단위·연령·앱별 정책을 검토하게 합니다. 교사 계정 성공으로 추정하지 않습니다.

근거　[Google Workspace for Education · 학생 계정 제한과 관리자 검토](https://support.google.com/edu/classroom/answer/11081157?hl=ko) / [Google Workspace for Education · 18세 미만 사용자의 외부 앱 접근 관리](https://support.google.com/a/answer/13288950)

## E19 개인 Google 계정을 만들지 않고도 참여할 수 있나요?

사용 전 · 학생 계정 사용 제한 · 설계 권고 · 확인 주체 교사와 에이전트

차단 시 실제 안내와 대체 경로를 봅니다. 개인 계정으로 정책을 우회하지 않고 A03과 한 번만 묻습니다.

교사 판단 후보　학교 계정 사용이 어려운 학생은 어떤 활동으로 참여할까요?

학교 계정이 없는 학생의 활동을 정해요. 개인 계정을 새로 만들지 않고 참여할 방법을 찾아요.

선택 예　종이 활동 / 선생님 시범 / 직접 답하기

근거　[Google Workspace for Education · 학생 계정 제한과 관리자 검토](https://support.google.com/edu/classroom/answer/11081157?hl=ko) / 교사개발자 안내서 3부 1장 15쪽

## E20 로그인한 사용자의 현재 학급 소속과 역할을 별도로 검증하나요?

중요 · Google 로그인 후 학급 접근 · 기술 보안 · 확인 주체 에이전트

계정 생성, 로그인, 자료 접근을 구분합니다. 학교 이메일만으로 반을 판정하지 않습니다. 서버나 DB 규칙이 검증된 계정과 현재 학급·역할·승인 상태를 확인하는지 E05·F03과 시험합니다. 승인 대기·거절·전출 시 접근과 계정 정리도 점검합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [Firebase Security Rules 단위 시험](https://firebase.google.com/docs/rules/unit-tests) Firebase 사용 시 / [Firebase · Google 로그인과 최초 사용자 생성](https://firebase.google.com/docs/auth/web/google-signin) / [Firebase · 계정 생성 전과 로그인 전 차단 함수](https://firebase.google.com/docs/auth/extend-with-blocking-functions)

## E21 학생이 숫자 몇 자리 같은 짧은 비밀번호로 로그인한다면 그 값을 서버만 확인하나요?

중요 · 숫자 몇 자리 학생 비밀번호 · 기술 보안 · 확인 주체 에이전트

숫자 몇 자리는 경우의 수가 적어 암호화만으로 지킬 수 없습니다. 저장값을 브라우저에서 읽을 수 없고 서버만 비교하는지, 처음 값을 첫 로그인 때 바꾸는지, 교사 화면에 값이 보이지 않고 초기화만 되는지 봅니다. 횟수 제한은 E06으로 보고, 실명·상담을 다루면 짧은 숫자를 쓰지 않습니다.

근거　[개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제5조 제6항, 제7조 제1항 / [OWASP 비밀번호 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) / [Firebase · 서버가 발급한 맞춤 토큰으로 로그인](https://firebase.google.com/docs/auth/web/custom-auth) Firebase 사용 시 / [Supabase · 비밀번호 보안 설정](https://supabase.com/docs/guides/auth/password-security) Supabase 사용 시

## E22 옆자리 학생이나 다음 사용자가 인증 정보를 볼 수 있나요?

중요 · 개인 비밀번호·인증 코드·QR 및 교실 화면 · 기술 보안 · 확인 주체 에이전트

비밀번호와 개인 인증 코드는 기본 ●●●● 표시, 선택적 보기·다시 가리기와 제출·로그아웃 후 입력 제거를 봅니다. 개인 QR은 본인에게만, 공용 입장 코드는 필요한 시간만 표시합니다. 전자칠판의 명단·코드, 자동 로그인·이전 탭·주소·기록도 확인합니다.

교사에게 설명할 때　화면의 점은 옆자리에서 읽기 어렵게 하는 표시예요. 저장된 값과 접근 권한은 별도로 보호해야 해요. 교사에게 기존 개인 비밀번호를 보여 주지 않고 초기화만 허용해요. 공용 코드는 본인 확인에 쓰지 않아요. 입력란에는 비밀번호 표시 방식을 적용하고, URL·방문 기록·기기 자동 완성·로그아웃 뒤 복원·화면 공유를 함께 점검한다. 버튼으로 잠시 보인 뒤 다시 가릴 수 있어야 한다. 오류 응답은 N05와 대조한다.

근거　[MDN 비밀번호 입력란의 표시 방식](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password) / [OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) / [OWASP 기록 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## E23 검증된 비밀번호 전용 도구가 충분한 설정과 고유한 값을 사용하나요?

중요 · 직접 비밀번호를 관리할 때만 · 기술 보안 · 확인 주체 에이전트

Argon2id 우선, 불가하면 scrypt, 환경 요건에 맞으면 PBKDF2를 검토합니다. bcrypt는 기존 시스템 위주입니다. 단순 SHA-256·SHA-1·MD5는 부적합합니다. 최신 OWASP 설정과 자동 생성한 고유 솔트를 확인하고 직접 구현을 피합니다.

교사에게 설명할 때　기본 안내는 “비밀번호 원문을 남기지 않고 검증된 도구로 확인해요.” 원리를 물을 때만 같은 비밀번호도 서로 다른 검증값이 되게 더하는 고유한 값(솔트)을 설명한다. 가상 사용자 두 명의 같은 비밀번호가 서로 다른 검증값을 갖는지와 올바른 검증·재설정 동작을 확인한다. 원문과 검증값을 보고하지 않는다. 안전한 도구가 없다면 자체 인증 구현만 보류하고 학교 승인 인증을 검토한다. 특정 알고리즘을 법적 의무로 말하지 않는다. 교사에게 설정을 확인하라고 하지 않는다. 에이전트가 허용된 범위에서 직접 살피고 확인하지 못한 부분만 표시한다.

근거　[OWASP 비밀번호 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

## E24 검증값과 분리해 관리할 비밀값의 보관·인계·복구 계획이 있나요?

권장 · 추가 비밀값을 검토하거나 이미 사용하는 경우 · 설계 권고 · 확인 주체 에이전트

비밀번호 보호에 별도로 더하는 비밀값(페퍼)은 선택 사항입니다. 도입 전 관리 부담과 교체 영향을 설명합니다. 적용하면 검증값과 분리된 비밀 저장소, 접근 제한·인계와 분실·유출 시 재설정 계획을 점검합니다. 노출은 L03을 우선합니다.

교사에게 설명할 때　필요성 검토는 선택 사항이다. 이미 사용 중이면 보관과 복구 점검은 생략하지 않는다. 페퍼 미사용만으로 실패 처리하지 않는다. 심화 요청이나 실제 운영 결정에 필요할 때만 용어를 소개한다. “학생마다 자동으로 다른 값을 붙이는지는 제가 점검할 항목이에요.”처럼 확인 주체를 밝힌다.

근거　[OWASP 비밀번호 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) / [OWASP 비밀 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
