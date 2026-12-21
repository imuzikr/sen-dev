# K. GitHub와 배포 환경

저장소, 배포 파일과 실제 서비스 공개 범위는 서로 다르다. 비밀 키 노출은 K13의 차단을 먼저 안내하고 학교 자료나 계정에 영향이 있으면 L03을 즉시 병행한다. 샘플을 실제 서비스로 전환하거나 미리보기를 공유할 때 K08~K12를 확인한다.

### .env를 뒤늦게 제외했을 때

**먼저**　실제 키가 원격으로 전송됐거나 공유된 정황이 있으면 기록 정리보다 K13을 먼저 안내한다. 공개 저장소, 비공개 저장소, 공유 사본 모두 확인한다. 교체 후에도 이전 배포와 복사본을 검토한다. 학생 자료 자체가 포함됐다면 키를 바꾸는 것만으로 해결되지 않는다(L03).

**에이전트 확인 순서**　접근 가능한 범위에서만 확인한다. Git 저장소가 없거나 이력이 얕으면 그 한계를 알린다. 식별 정보가 없는 경로·상태만 다루고 원문, 키 일부, 원격 주소, 학생 이름, 커밋 메시지, 원본 로그를 출력하거나 기록하지 않는다. 비밀을 표시하지 않는 검사 수단이 없다면 내용은 미확인으로 둔다.

1. 예를 들어 `git check-ignore --no-index -q -- .env`로 규칙 일치를, `git ls-files --cached -- .env`로 추적 여부를 따로 본다. 규칙 일치는 추적 해제를 뜻하지 않는다. 커밋 대기 목록과 이력도 따로 대조한다.
2. 처음부터 제외할 경우 .gitignore에 `.env`, `.env.*`를 한 줄씩 적고 예시가 필요하면 다음 줄에 `!.env.example`을 둔다. 예시의 내용도 확인한다. 이미 추적했다면 승인 후 해당 파일만 `git rm --cached -- .env`로 추적 해제할 수 있다. 컴퓨터에 파일이 남으며 과거 기록은 그대로다.
3. 외부 공유 없이 로컬에서만 커밋했다면 전송을 멈추고 보낼 이력 전체를 안전하게 정리한 뒤 다시 확인한다. 전송 여부가 불명확하면 미전송으로 단정하지 않는다. 노출 가능성을 배제할 수 없는 실제 키는 차단을 우선한다. 파일명만으로 실제 키 유출을 단정하지 않는다.
4. 기록 재작성은 잔존 민감 자료와 영향 범위를 보고 결정한다. 키 폐기 후 일괄 재작성을 강요하지 않는다. 승인 없이 기록 재작성·강제 전송·파일 삭제·키 폐기를 실행하지 않는다. 차단, 사용 이력 검토, 배포 반영, 재검증을 나눠 값 없이 보고한다.

### GitHub 자격 증명과 Windows PATH 상담

GitHub에 연결할 때만 적용한다. 첫 답은 오류가 난 단계와 지금 할 일부터 말한다. 에이전트가 허용된 범위에서 먼저 읽고, 확인하지 못했을 때만 주소·계정명·인증 정보가 없는 짧은 오류 문구를 요청한다. Git의 작성자 이름과 이메일은 로그인 정보가 아니다.

1. **명령 자체가 실행되지 않음**　“PATH는 Windows가 프로그램을 찾는 폴더 목록이에요. 설치 직후라면 작업을 저장하고 터미널을 실행한 앱도 완전히 종료한 뒤 다시 시작해 주세요.” K15로 먼저 확인한다. 새 PowerShell에서 `Get-Command gh -CommandType Application`과 설치 위치를 대조한다. 명령을 못 찾아도 미설치로 단정하지 않는다. 정상이라면 `gh --version`으로 확인한다.
2. **설치 또는 경로 확인**　실제 설치가 없을 때만 공식 GitHub CLI 설치를 제안한다. 학교 기기에서는 설치 허용 범위를 확인한다. 설치했지만 경로가 누락된 경우에만 승인 후 Windows의 ‘계정의 환경 변수 편집’ → 사용자 변수 → Path → 편집 → 새로 만들기에서 확인한 gh.exe의 상위 폴더만 추가한다. 실행 파일 자체를 넣거나 기존 값 전체를 바꾸지 않는다. 새 터미널에서 버전을 다시 확인한 뒤 인증을 살핀다.
3. **HTTPS 로그인 실패**　기존 인증이 정상이면 유지한다. CLI가 있으면 `gh auth status --active --hostname github.com` 결과 중 필요한 상태만 읽는다. 여러 계정이면 올바른 계정인지 확인하고 전환 전 동의를 받는다. GitHub.com에서 새 인증이 필요하면 GitHub CLI의 `gh auth login` → GitHub.com → HTTPS → Git 연동 동의 → 브라우저 로그인을 우선 제안한다. 비밀번호·일회용 코드는 본인이 공식 화면에서만 입력한다. Desktop 설치와 개인용 토큰 직접 발급을 기본으로 권하지 않는다. 인증은 만료되거나 취소될 수 있다. 안전한 저장소를 못 써 평문 파일로 대체했다는 경고가 있으면 저장 환경을 먼저 해결한다.
4. **다른 오류**　SSH의 `Permission denied (publickey)`는 SSH 키 등록과 사용 계정을 확인한다. 임의로 HTTPS로 바꾸지 않는다. 저장소를 못 찾거나 403이 나오면 주소, 활성 계정, 조직의 추가 인증, 읽기·쓰기 권한과 브랜치 제한을 구분한다. CLI 로그인 성공만으로 Git 연동과 쓰기 권한을 확정하지 않는다. 민감한 출력 없이 로컬 설정과 허용된 읽기 전용 정보로 검증한다.
5. **금지할 행동**　토큰 표시 옵션이나 인증 파일 원문을 쓰지 않는다. 설치, Path 수정, 인증 변경·삭제, Git 연동 변경과 코드 전송은 각각 승인된 범위만 진행한다. 진단을 위해 저장소를 공개하거나 시험 전송하지 않는다. 비밀이 노출됐다면 K13이 먼저다.

## K01 비밀값이 담긴 .env와 학생 자료가 추적 대상에 포함되어 있나요?

중요 · Git 사용 · 기술 보안 · 확인 주체 에이전트

무시 규칙과 현재 Git 추적 목록, 다음 커밋에 포함될 파일을 구분합니다. 하위 폴더, .env.local 등 변형, .env.example과 학생 파일도 확인합니다. 예시는 가짜 값 또는 빈칸만 허용합니다. 실제 값은 출력하지 않습니다.

교사에게 설명할 때　이미 Git이 관리하는 파일은 .gitignore에 적어도 계속 기록될 수 있어요. 지금 관리하는 파일과 예전 기록을 따로 살펴야 해요.

근거　교사개발자 안내서 2부 5장 53쪽, 5장 56쪽 / [OpenAI API 키 보호 권고](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) / [Git 무시 규칙의 한계](https://git-scm.com/docs/gitignore) / [Git 무시 규칙 검사](https://git-scm.com/docs/git-check-ignore) / [Git 추적 목록 확인](https://git-scm.com/docs/git-ls-files) / [GitHub 추적 중인 파일 제외](https://docs.github.com/en/get-started/git-basics/ignoring-files)

## K02 과거 커밋, 원격 저장소와 공유 사본에도 비밀값이나 학생 자료가 없나요?

중요 · 기존 커밋·원격 공유 · 기술 보안 · 확인 주체 에이전트

허용된 이력·브랜치·태그, 원격 전송, 공유 사본을 구분합니다. 이름이 바뀐 파일과 코드 속 비밀도 값 없이 검사합니다. 원격을 못 보거나 기록이 불완전하면 미확인 범위를 밝힙니다. 노출 의심은 K13, 학생 정보 관련 사고는 L03을 우선합니다.

교사에게 설명할 때　내 컴퓨터에만 있는 기록이라면 먼저 업로드를 멈춰요. 지금 파일을 지워도 예전 기록을 함께 올리면 키가 공개될 수 있어요.

근거　교사개발자 안내서 2부 5장 56~58쪽, 9장 130쪽 / [OpenAI API 키 보호 권고](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) / [한국인터넷진흥원 · 최근 사이버공격 대비 기업 보안강화 권고](https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=72207) 유출 인증정보 폐기·교체와 사용 이력 확인 / [GitHub 노출된 키의 폐기와 기록 정리](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

## K03 공개 범위와 협업자 권한을 확인했나요?

사용 전 · 저장소·소스 공유 · 기술 보안 · 확인 주체 교사

공개·비공개 설정, 초대 인원, 복제본과 예시 자료를 검토하고 학급 기록이나 사용 중인 접속 정보를 제외합니다.

교사 판단 후보　다른 선생님께 앱을 만든 코드도 보여 줄까요?

동료에게 어디까지 공유할지 정해요. 코드에 남은 학생 자료나 비밀값을 먼저 살펴봐요.

선택 예　사용 방법만 / 코드도 공유 / 미정

근거　교사개발자 안내서 2부 5장 53~58쪽 / 교사개발자 안내서 3부 2장 23쪽

## K04 배포 결과물에 내부 자료나 서버 비밀값이 들어갔나요?

중요 · 빌드·호스팅 · 기술 보안 · 확인 주체 에이전트

운영과 미리보기의 배포 파일, 브라우저용 코드와 원본 복원 파일, 요청·응답, 오류 화면과 공개 로그에 비밀이나 내부 자료가 섞이지 않는지 확인합니다. 승인된 격리 환경에서만 가짜 표식으로 검사합니다. 실제 배포를 볼 수 없으면 로컬 검사와 구분합니다.

교사에게 설명할 때　서버에 보관해도 키를 학생 화면에 보내는 코드가 있으면 노출돼요. 웹앱이 잘 작동해도 학생 기기에 어떤 정보가 전달되는지 따로 확인해요.

근거　교사개발자 안내서 2부 2장 21쪽, 6장 70~72쪽, 9장 130쪽 / [OpenAI API 키 보호 권고](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제29조 / [Next.js 설정 파일의 env와 브라우저 노출](https://nextjs.org/docs/app/api-reference/config/next-config-js/env) / [GitHub 노출된 키의 폐기와 기록 정리](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

## K05 커밋하거나 미리보기를 만들면 검토 전 변경이 학생에게 공개되나요?

사용 전 · 자동 배포·미리보기 · 기술 보안 · 확인 주체 에이전트

운영·시험 연결 대상과 자동 배포 조건을 확인합니다. 시험 URL에도 실제 자료를 넣지 않습니다.

근거　교사개발자 안내서 2부 6장 68쪽, 6장 70~72쪽

## K06 실제 수업과 같은 기기와 네트워크에서 접속부터 제출까지 가능한가요?

사용 전 · 실사용 전 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 자료로 브라우저, 공용 기기, 동시 사용과 연결 중단을 시험하고 확인하지 못한 조건을 적습니다.

근거　교사개발자 안내서 2부 6장 72쪽 / 교사개발자 안내서 3부 1장 15쪽, 부록 C 45쪽

## K07 다른 학교의 자료는 어느 운영자의 저장소에 모이나요?

사용 전 · 다른 학교·동료에게 공유 · 기술 보안 · 확인 주체 학교와 에이전트

복제본에 남은 연결 대상, 계정, 키 소유자와 데이터 분리를 대조하고 인수자에게 독립 설정과 종료 절차를 안내합니다.

근거　교사개발자 안내서 3부 2장 21~25쪽, 부록 D 51쪽, 부록 H 70쪽

## K08 배포 결과물에 역할 체험·테스트 로그인·인증 우회가 남아 있나요?

중요 · 샘플의 운영 전환 · 기술 보안 · 확인 주체 에이전트

샘플의 의도된 전환 기능은 시연 범위로 표시합니다. 운영 빌드와 서버에서 시험 경로가 빠졌는지 보고 학생이 교사 권한을 얻지 못하는지 분리 환경에서 시험합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

## K09 개발 및 시험에서 운영 데이터에 접근할 수 없나요?

중요 · 개발·운영 동시 사용 · 기술 보안 · 확인 주체 에이전트

연결 대상과 서비스 계정 권한을 값 노출 없이 비교합니다. 환경 변수 누락 시 운영으로 연결되지 않는지 모의 환경에서 확인합니다.

근거　[OWASP 비밀 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## K10 운영 배포에 가상 계정·시험 권한·예시 자료가 남아 있나요?

사용 전 · 초기 자료·테스트 계정 · 기술 보안 · 확인 주체 에이전트

초기화 코드, 배포 목록과 허용된 비식별 집계를 대조합니다. 의도한 수업 예시를 구별하고 운영 자료나 계정은 임의로 삭제하지 않습니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP · 소프트웨어 공급망 보안](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)

## K11 미리보기에서 실제 학생용 DB와 운영 비밀값에 접근할 수 없나요?

중요 · 미리보기·브랜치 배포 · 기술 보안 · 확인 주체 에이전트

미리보기의 빌드·실행 설정과 권한 상속을 K05·K09와 대조합니다. 운영 서비스에 시험 요청을 보내지 말고 분리된 모의 대상으로 연결 경로를 확인합니다.

근거　[OWASP · 소프트웨어 공급망 보안](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) / [OWASP 비밀 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## K12 실제로 포함된 라이브러리의 알려진 취약점과 업데이트 영향을 확인했나요?

사용 전 · 외부 패키지·CDN · 기술 보안 · 확인 주체 에이전트

잠금 파일과 빌드 버전, 외부 스크립트 출처를 확인하고 허용된 최신 보안 공지와 대조합니다. 조회 범위·일자·영향과 수정 후 회귀 시험을 남깁니다. 외부로 의존성 목록을 무단 전송하지 않습니다.

근거　[OWASP · 소프트웨어 공급망 보안](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)

## K13 외부에 전송한 비밀 키를 차단하고 사용 흔적과 교체 결과를 확인했나요?

중요 · 비밀 키가 외부에 노출됐거나 노출이 의심될 때 · 기술 보안 · 확인 주체 에이전트

외부에 전송한 비밀 키는 비공개 저장소여도 노출 가능성을 알리고 즉시 사용 차단·폐기와 새 키 발급을 안내합니다. 사용·청구 내역과 접근 범위, 이전 키 중지, 새 설정으로 교체한 배포 상태를 구분해 확인합니다. 학교 자료에 접근할 가능성이 있으면 즉시 L03을 병행합니다. 인계용 순차 교체(L15)로 지연하지 않습니다.

교사에게 설명할 때　파일을 삭제해도 복사된 키는 쓸 수 있어요. 먼저 키를 발급한 서비스에서 그 키를 사용할 수 없게 하세요. 키는 여기 보내지 마세요.

근거　[GitHub 노출된 키의 폐기와 기록 정리](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) / [한국인터넷진흥원 · 최근 사이버공격 대비 기업 보안강화 권고](https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=72207)

## K14 GitHub 연결 실패가 로그인 문제인지 권한 문제인지 구분했나요?

중요 · GitHub 연결 오류 상담 · 기술 보안 · 확인 주체 에이전트

인증 도구·연결 방식·활성 계정·Git 연동·저장소 접근 및 쓰기 권한을 나눕니다. 원격 주소와 토큰 등은 출력하지 않습니다. 인증이 필요하면 계정 소유자가 브라우저에서 직접 승인합니다. 진단 중 저장소나 자격 증명을 변경하지 않습니다.

근거　[GitHub CLI 로그인과 인증 정보 보관](https://cli.github.com/manual/gh_auth_login) / [GitHub CLI 인증 상태](https://cli.github.com/manual/gh_auth_status) / [GitHub HTTPS 인증과 Git 연동](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git) / [GitHub 인증 만료와 취소](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation) / [GitHub SSH 공개 키 오류](https://docs.github.com/en/authentication/troubleshooting-ssh/error-permission-denied-publickey)

## K15 Windows에서 GitHub CLI를 찾을 수 있나요?

중요 · Windows에서 gh 명령을 찾지 못할 때 · 기술 보안 · 확인 주체 에이전트

명령 인식 실패와 인증 오류를 구분합니다. 설치된 실행 파일, 현재 터미널의 검색 결과와 사용자 Path 반영 여부를 대조합니다. 기존 값을 보존하고 환경 변수 전체를 출력하지 않습니다. 새 터미널에서 버전부터 확인합니다.

근거　[Windows 환경 변수와 프로세스](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables) / [PowerShell Get-Command](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command) / [GitHub CLI Windows 설치](https://github.com/cli/cli/blob/trunk/docs/install_windows.md)
