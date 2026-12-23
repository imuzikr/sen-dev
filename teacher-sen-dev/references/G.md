# G. Apps Script·스프레드시트 및 공통 자유 입력

시트 원본 공유, 웹앱 접속 허용 범위, 실행 주체, 서버 권한 검사를 각각 확인한다. 시트에 학생 글을 저장하면 G11~G26 중 해당 항목을 고른다. 공유 데이터를 읽고 갱신하는 경우에 G12를 적용하고, LockService를 사용하면 G13~G16을 확인한다. 읽기 전용 도구에 쓰기 잠금을 요구하지 않는다. 기존 ID를 유지한 G19·G20·G22~G26은 모든 환경에서 관련 기능에 공통 적용한다. G21은 시트 수식 해석 경로에만 적용한다. 시트 외에도 CSV·엑셀 내보내기에는 G27을 적용한다.

평가를 운영하면 [형성평가와 응시 관리](Q.md)에서 관련 문항만 고른다.

시트 외 환경에도 적용되는 [자유 입력 공통 점검](input.md) · [G19](input.md#g19) · [G20](input.md#g20) · [G22](input.md#g22) · [G23](input.md#g23) · [G24](input.md#g24) · [G25](input.md#g25) · [G26](input.md#g26)

학생을 구분하거나 학급 가입을 제안하기 전에 [선택 전 점검](intent.md)에서 해당 사례를 먼저 확인한다.

## 교사에게 안내할 주의 사항

구현 중에만 설명 의사를 아직 모르면 한 번 제안한다. 일반 질문은 바로 대답하고 설명 의사를 다시 묻지 않는다. 설명 요청 시 관련 위험 세 가지 이내만 골라 짧게 설명한다. 설명을 거절해도 기술 점검과 근거 보고는 수행한다. 전문가용 설정은 에이전트가 점검하고 원리는 원할 때만 설명한다.

1. **함수 나누기**　화면에서 꼭 필요한 함수만 직접 부를 수 있게 합니다. 나머지는 이름 끝에 밑줄(_)을 붙여 브라우저에서 직접 부를 수 없게 해요. (G04, G05)
2. **교사용 기능 보호**　교사용 요청을 받는 함수는 요청할 때마다 서버에서 교사 자격과 권한을 확인해요. 실제 처리 함수도 권한 확인을 거친 뒤에만 실행해요. (G06, F02)
3. **비밀번호 보호**　학교에서 허용한 기존 로그인 방법을 먼저 살펴요. 직접 관리하면 비밀번호 원문을 코드·시트·서버 설정·기록에 남기지 않고 검증된 도구로 확인해요. 반복 시도도 제한해요. (E06, E15, E23, E24)
4. **스프레드시트 비공개**　원본 시트는 선생님만 열 수 있게 두고 링크 공유를 켜지 않습니다. 학생은 시트를 직접 열지 않고 앱을 통해서만 저장해요. (G01)
5. **배포 설정**　누구의 권한으로 시트에 쓸지와 누가 웹앱에 들어올지를 따로 정해요. 계획할 때 운영 범위를 정하고 배포할 때 두 선택값과 이유를 안내해요. 설정이 바뀌면 다시 확인해요. (G02, G03, G10)
6. **보내는 내용 줄이기**　학생에게 보내는 응답에는 그 학생에게 필요한 것만 담습니다. 다른 학생의 기록이나 교사 메모가 섞이지 않게 해요. (G08)
7. **글과 계산 구분**　학생이 =1+1을 써도 2로 바뀌지 않고 그대로 남는지 확인해요. x=10도 그대로 보존해요. 내려받은 파일도 따로 확인해요. (G21, G27)
8. **동시 저장**　여러 명이 한꺼번에 제출해도 답이 빠지거나 덮어써지지 않게 해요. 같은 값을 함께 바꾸는 구간에 필요한 경우 LockService를 쓰고, 대기 실패 시 입력은 남겨요. 오류가 나도 잠금을 풀어요. (G11~G16, G18)
9. **두 번 누르기**　저장 버튼을 두 번 눌러도 한 번만 저장되게 합니다. (G17)
10. **입력 검사**　화면뿐 아니라 서버에서도 필수값, 숫자 형식, 글자 수를 검사합니다. 학생이 쓴 글은 화면에 글자 그대로 보이게 해요. (G19, G20, G22)
11. **저장 완료 표시**　시트에 실제로 저장된 것을 확인한 뒤에만 ‘저장했어요’를 보여 줍니다. 실패하면 쓴 내용을 지우지 않아요. (G25, G26)
12. **권한 범위**　스크립트가 요청하는 권한은 필요한 시트와 작업으로 한정합니다. 쓰지 않는 예약 작업은 지워요. (G09)
13. **로그인 실패 안내**　가입 여부가 드러나지 않도록 “이메일 또는 비밀번호를 확인해 주세요.”라고 안내해요. 빈칸과 잘못된 형식은 어디를 고칠지 알려 줘요. (E09)
14. **화면 보호**　비밀번호와 개인 인증 코드는 ●●●●처럼 가려요. 공용 참여 코드는 필요한 때만 보여 줘요. 이전 학생의 코드가 다음 사람에게 보이지 않는지도 확인해요. (E22)
15. **인계**　선생님 계정이 바뀌어도 예약 작업과 배포가 유지되는지 확인해요. 비용과 비밀 키는 따로 정리해요. (L05, L14~L16)

### Apps Script를 계획할 때와 배포할 때

**계획할 때**　누가 쓸지 결정된 내용부터 반영한다. 교사만 보는 도구라면 ‘나만’을 우선 검토한다. 한 반이 개인별 소감을 내는 앱이라면 학생이 시트를 직접 열지 않고 서버가 등록된 학생인지 확인한 뒤 저장하도록 제안한다. 불필요한 계정 정보는 받지 않는다. 교사용 요청은 매번 교사 자격과 담당 반을 확인한다.

**배포 직전**　교사용 비공개 시트에 같은 학교 학생이 제출하는 예라면 아래 두 선택과 이유를 먼저 설명한다. 배포 → 새 배포 → 웹 앱에서 선택한다. 기존 배포는 배포 관리에서 실제 학생용 버전을 확인한다.

|화면에서 찾을 항목|이 예에서 검토할 선택|이유와 한계|
|---|---|---|
|다음 사용자 인증 정보로 실행|나(담당 교사가 배포하는 경우)|교사 권한으로 시트에 써서 학생에게 원본을 공유할 필요가 없어요. 서버가 학생과 교사의 권한을 검사해야 해요.|
|액세스 권한이 있는 사용자|학교 조직 내부(같은 도메인)|외부인의 접속을 줄여요. 같은 도메인을 여러 학교가 함께 쓸 수도 있어요. 우리 반인지는 따로 확인해요.|

‘나’는 보통 소유자 권한이며 공유 드라이브에서는 배포자 권한이다. ‘웹 앱에 액세스하는 사용자’는 각 접속자의 승인과 파일 권한이 적용된다. 두 설정이 맞아도 학생 신원을 확인할 수 없으면 개인별 제출과 조회를 보류한다. 다른 도메인 학생이 있거나 해당 선택지가 없으면 관리자 허용 범위와 대체 인증 수단을 확인하고 공개 대상을 임의로 넓히지 않는다. 무기명 활동에는 불필요한 본인 확인을 추가하지 않는다. 설정과 접근 결과를 확인할 수 없을 때만 G10의 안내를 쓴다.

## G01 학생이나 링크만 받은 사람도 교사용 원본을 열 수 있나요?

중요 · 교사용 원본 시트 · 기술 보안 · 확인 주체 에이전트

일반 액세스, 직접 공유, 그룹과 상위 폴더 권한을 대조합니다. 공유 설정으로 권한 없는 사람에게 공개되지 않게 하고 원본은 담당자만 접근하도록 제안합니다.

근거　교사개발자 안내서 2부 3장 37쪽, 7장 92쪽 / [Google Drive 공유 권한](https://support.google.com/drive/answer/2494822?hl=ko) / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제6조 제3항

## G02 웹앱 접속을 허용할 사람과 실제 배포 설정이 일치하나요?

중요 · 웹앱 배포 · 기술 보안 · 확인 주체 교사(참여 범위) · 에이전트(설정 대조)

실제 배포의 ‘액세스 권한이 있는 사용자’를 교사가 정한 대상과 대조합니다. 나만, 같은 도메인, Google 로그인 사용자 전체, 비로그인 포함 중 가능한 최소 범위를 검토합니다. 계정·관리 정책별 선택지와 시트 공유(G01), 서버 권한(G06·F02)을 구분합니다.

교사에게 설명할 때　같은 학교 계정으로 들어와도 다른 반일 수 있어요. 우리 반 명단이나 승인 상태를 서버에서 따로 확인해요. 누구나 들어올 수 있게 하면 링크가 퍼졌을 때 외부인도 제출할 수 있어요.

교사 판단 후보　이 웹앱은 어느 학급이나 학교까지 사용하도록 할까요?

수업에 참여할 반을 정해요. 다른 반의 자료가 섞이지 않도록 해요.

선택 예　한 반 / 여러 반 / 직접 답하기

근거　교사개발자 안내서 2부 3장 37쪽 / [Apps Script 웹앱 실행 권한](https://developers.google.com/apps-script/guides/web) / [Apps Script 웹앱의 접속 범위와 실행 계정](https://developers.google.com/apps-script/manifest/web-app-api-executable)

## G03 누구의 권한으로 실행하며 실제 접속자를 별도로 확인할 수 있나요?

중요 · 교사·학생 권한 분리 · 기술 보안 · 확인 주체 에이전트

실행 계정(getEffectiveUser)을 제출자로 쓰지 않습니다. 같은 조직도 getActiveUser().getEmail() 결과를 검증합니다. 비었거나 신뢰할 수 없으면 교사용 기능과 개인별 제출·조회를 거부합니다. 입력 학번이나 화면이 보낸 이메일로 대신하지 않습니다.

교사에게 설명할 때　선생님 권한으로 저장해도 학생의 이메일을 항상 알 수 있는 것은 아니에요. 학생 권한으로 실행하면 학생이 비공개 시트에 쓸 수 없을 수 있어요. 이때 시트를 학생에게 공유하지 말고 저장 방법을 다시 정해요.

근거　교사개발자 안내서 2부 3장 37쪽 / [Apps Script 사용자 식별 제한](https://developers.google.com/apps-script/reference/base/session) / [Apps Script 웹앱 실행 권한](https://developers.google.com/apps-script/guides/web) / [Apps Script 웹앱의 접속 범위와 실행 계정](https://developers.google.com/apps-script/manifest/web-app-api-executable)

## G04 학생에게 필요한 최소한의 서버 진입점만 열려 있나요?

중요 · 학생 브라우저에서 서버 호출 · 기술 보안 · 확인 주체 에이전트

학생 동작 목록과 호출 가능한 함수를 비교하여 불필요한 관리·내부 처리 진입점을 찾습니다.

근거　교사개발자 안내서 2부 3장 37쪽 / [Apps Script 서버 함수와 비공개 함수](https://developers.google.com/apps-script/guides/html/communication)

## G05 내부 함수는 브라우저에서 직접 호출할 수 없도록 분리했나요?

중요 · 내부 처리 함수 · 기술 보안 · 확인 주체 에이전트

Apps Script에서 이름 끝의 밑줄 등으로 내부 함수를 분리했는지 봅니다. 공개 함수의 권한 검사도 따로 확인합니다.

근거　교사개발자 안내서 2부 3장 37쪽 / [Apps Script 서버 함수와 비공개 함수](https://developers.google.com/apps-script/guides/html/communication)

## G06 모든 교사용 요청이 문지기 함수 또는 동등한 서버 권한 검사를 거치나요?

중요 · 교사용 요청 · 기술 보안 · 확인 주체 에이전트

조회·수정·삭제·내보내기 각 진입점에서 호출자와 담당 학급을 확인하고 실패 시 거부하는지 대조합니다.

근거　교사개발자 안내서 2부 3장 37쪽, 8장 107쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [Apps Script 사용자 식별 제한](https://developers.google.com/apps-script/reference/base/session) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제29조

## G07 요청자가 허용된 행과 열만 다룰 수 있나요?

중요 · 시트 행 조회·변경 · 기술 보안 · 확인 주체 에이전트

사용자가 고른 행 번호만으로 허용하지 않고 서버가 학생과 기록 소유 관계를 확인하는지 봅니다.

근거　교사개발자 안내서 2부 7장 92쪽, 8장 107쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## G08 학생에게 응답을 보낼 때 다른 학생 기록이나 교사 메모가 함께 전달되나요?

중요 · 시트 자료 반환 · 기술 보안 · 확인 주체 에이전트

가상 행으로 서버가 반환하는 필드와 학생 화면에 필요한 필드를 대조합니다.

근거　교사개발자 안내서 2부 3장 37쪽, 7장 92쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## G09 스크립트 권한과 예약 작업이 필요한 문서와 작업으로 한정되어 있나요?

사용 전 · 스크립트 권한·자동 실행 · 기술 보안 · 확인 주체 에이전트

사용 서비스, 승인 범위, 실행 계정과 트리거 목록을 대조하고 다른 문서 접근 필요성을 검토합니다.

근거　교사개발자 안내서 2부 3장 37쪽 / 교사개발자 안내서 3부 부록 H 69쪽

## G10 검토한 버전과 실제 서비스 버전이 같나요?

사용 전 · 수정 후 배포 준비 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

배포 → 배포 관리에서 학생용 주소(/exec)의 버전과 두 설정을 대조합니다. 시험 주소(/dev)와 구분합니다. 설정·배포자·버전 변경 뒤 교사, 등록 학생 둘, 다른 반, 외부인, 비로그인의 접근과 학생 간 조회·관리 요청 차단을 모의 시험합니다. 직접 배포하지 않습니다.

교사에게 설명할 때　제가 배포 화면을 볼 수 없을 때는 두 항목의 선택 문구만 알려 주세요. 이메일·주소·인증 정보는 보내지 마세요. 실제 계정으로 확인하지 못한 결과는 따로 표시할게요.

근거　교사개발자 안내서 2부 3장 37쪽, 6장 72쪽 / [Apps Script 웹앱 실행 권한](https://developers.google.com/apps-script/guides/web) / [Apps Script 배포별 버전 확인](https://developers.google.com/apps-script/guides/versions)

## G11 여러 학생이 동시에 제출해도 한 학생의 답이 다른 답을 덮어쓰거나 빠지지 않나요?

중요 · 여러 학생의 시트 제출 · 기술 보안 · 확인 주체 교사와 에이전트

교사와 예상 동시 인원, 제출 횟수, 수정 허용 여부를 정합니다. 마지막 행을 읽어 다음 행을 정하거나 같은 셀의 합계를 바꾸는 경로를 찾아 가상 제출별 내용과 저장 위치를 대조합니다.

교사 판단 후보　한 번에 몇 명이 글을 보내나요?

여러 명이 함께 글을 보낼 때를 시험해요. 학생 수에 맞춰 글이 빠지지 않는지 제가 확인할게요.

선택 예　예상 인원 / 미정

근거　교사개발자 안내서 2부 3장 37쪽 / [Apps Script LockService](https://developers.google.com/apps-script/reference/lock/lock-service) / [Google Sheets appendRow와 수식 해석](https://developers.google.com/apps-script/reference/spreadsheet/sheet#appendrowrowcontents)

## G12 같은 데이터를 읽고 변경하는 작업 전체를 LockService 또는 동등한 방법으로 보호하나요?

중요 · 공유값을 읽은 뒤 갱신 · 기술 보안 · 확인 주체 에이전트

공유값을 읽기 전부터 기록을 반영할 때까지 모든 쓰기 경로가 같은 규칙을 따르는지 확인합니다. 서로 독립된 쓰기라면 잠금이 불필요한 근거를 남깁니다. 외부 API 호출은 잠금 구간에서 분리합니다.

근거　[Apps Script LockService](https://developers.google.com/apps-script/reference/lock/lock-service) / [Apps Script Lock 획득·해제와 flush](https://developers.google.com/apps-script/reference/lock/lock)

## G13 서로 다른 학생의 요청을 같은 잠금으로 조정하나요?

중요 · Apps Script 웹앱의 사용자 간 잠금 · 기술 보안 · 확인 주체 에이전트

동일 프로젝트의 공유 작업에는 `getScriptLock()`을 검토합니다. `getUserLock()`은 사용자별이고 웹앱의 `getDocumentLock()`은 null을 반환합니다. 다른 프로젝트나 시트 직접 편집은 이 잠금으로 보호되지 않으므로 별도로 확인합니다.

근거　[Apps Script LockService](https://developers.google.com/apps-script/reference/lock/lock-service)

## G14 잠금 대기 시간이 지나면 저장을 중단하고 학생에게 다음 행동을 알려 주나요?

중요 · 잠금 획득 · 기술 보안 · 확인 주체 에이전트

잠금 객체 생성 후 실제 획득 여부를 확인합니다. `tryLock()`의 false 또는 `waitLock()`의 시간 초과 예외가 발생하면 쓰지 않고, 완료 표시 없이 다시 시도할 방법을 안내하는지 봅니다.

근거　[Apps Script LockService](https://developers.google.com/apps-script/reference/lock/lock-service) / [Apps Script Lock 획득·해제와 flush](https://developers.google.com/apps-script/reference/lock/lock)

## G15 저장 중 오류가 발생해도 획득한 잠금을 해제하나요?

중요 · 잠금 해제 · 기술 보안 · 확인 주체 에이전트

획득에 성공한 경로에서 예외나 조기 반환이 발생해도 `finally` 등으로 `releaseLock()`을 실행하는지 살핍니다. 다음 가상 제출이 처리되는지 확인합니다.

근거　[Apps Script Lock 획득·해제와 flush](https://developers.google.com/apps-script/reference/lock/lock)

## G16 잠금을 풀기 전에 대기 중인 시트 변경을 반영하나요?

중요 · 잠금 안에서 SpreadsheetApp으로 쓰기 · 기술 보안 · 확인 주체 에이전트

`SpreadsheetApp.flush()`가 필요한 쓰기 작업 뒤, 잠금 해제 전에 호출되는지 확인합니다. 반영 중 오류가 발생해도 잠금을 풀고 성공으로 표시하지 않아야 합니다.

근거　[Apps Script Lock 획득·해제와 flush](https://developers.google.com/apps-script/reference/lock/lock)

## G17 버튼을 두 번 누르거나 같은 요청을 다시 보내면 한 번만 저장되나요?

중요 · 연속 클릭·응답 유실 · 기술 보안 · 확인 주체 교사와 에이전트

한 번의 제출에는 같은 요청 ID를 재사용하고 새 제출에는 새 ID를 부여합니다. 서버가 제출자와 활동 범위에서 중복 확인과 기록을 함께 보호하는지 살핍니다. 버튼 비활성화만으로 완료 처리하지 않습니다.

교사 판단 후보　다시 제출하면 이전 글도 남길까요, 새 글만 남길까요?

다시 제출한 글을 어떻게 남길지 정해요. 실수로 두 번 누른 경우와 새로 쓴 경우를 구분해요.

선택 예　두 글 모두 / 최신 글만 / 미정

근거　[Apps Script Lock 획득·해제와 flush](https://developers.google.com/apps-script/reference/lock/lock) / [Apps Script 서버 함수와 비공개 함수](https://developers.google.com/apps-script/guides/html/communication)

## G18 한 학급이 한꺼번에 제출해도 각자 쓴 내용이 정확히 한 번씩 남나요?

사용 전 · 학급 동시 제출 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

분리한 시험 시트에서 가상 학생별 동시 제출과 같은 요청의 재전송을 시험합니다. 학생·평가·응시 회차·요청 ID별 기대 답과 실제 행을 대조합니다. 건수가 같아도 누락·중복·작성자 또는 내용 불일치가 있으면 실패입니다. 대기 시간·실패 안내와 K06도 기록합니다.

교사에게 설명할 때　가상으로 마쳤다고 가정한 대화에서는 시험을 실행하지 않았다고 밝힌다. 실제 시험은 환경, 시도 인원과 요청 수, 예상·실제 건수, 누락·중복·다른 학생에게 저장·내용 변경, 실패·응답 미확인 및 재시험 결과를 보고한다. 모르는 수치는 미확인으로 둔다. 원문과 식별값은 보고하지 않는다.

근거　교사개발자 안내서 2부 3장 37쪽 / [Apps Script 사용량과 동시 실행 제한](https://developers.google.com/apps-script/guides/services/quotas) / [Apps Script Lock 획득·해제와 flush](https://developers.google.com/apps-script/reference/lock/lock)

## G21 학생이 등호로 시작하는 글을 써도 수식으로 실행되지 않나요?

중요 · 시트에 자유 입력 저장 · 기술 보안 · 확인 주체 에이전트

시트에 저장하는 답안·소감·댓글·AI·외부 응답을 확인합니다. appendRow, setValue, setValues는 등호로 시작하면 수식으로 해석합니다. RAW 등으로 원문을 보존하고 가상 =1+1과 x=10이 그대로 남고 수식이 없는지 봅니다.

교사에게 설명할 때　“=1+1”을 썼을 때 2로 바뀌지 않고 글 그대로 남아야 해요. 문장 중간의 등호까지 지우지 않아요. 내려받은 파일은 G27로 다시 확인한다.

근거　[Google Sheets appendRow와 수식 해석](https://developers.google.com/apps-script/reference/spreadsheet/sheet#appendrowrowcontents) / [Sheets API ValueInputOption과 RAW](https://developers.google.com/workspace/sheets/api/reference/rest/v4/ValueInputOption) / [Google Sheets Range · setValue와 setValues](https://developers.google.com/apps-script/reference/spreadsheet/range) / [OWASP CSV 수식 해석 예방](https://community.owasp.org/attacks/CSV_Injection)

## G27 내려받은 파일을 다시 읽어도 원문이 수식으로 실행되지 않나요?

사용 전 · CSV·엑셀로 저장하거나 내려받을 때 · 기술 보안 · 확인 주체 에이전트

자유 입력과 외부 응답이 있는 칸을 대상 프로그램별로 가상 시험합니다. 등호·더하기·빼기·골뱅이·구분자·줄바꿈과 정상 음수·수식을 구분합니다. 문자형 셀을 우선하고 CSV 따옴표만으로 보장하지 않습니다. 재개방 결과와 변형·미시험 범위를 기록합니다.

근거　[OWASP CSV 수식 해석 예방](https://community.owasp.org/attacks/CSV_Injection) / [Sheets API ValueInputOption과 RAW](https://developers.google.com/workspace/sheets/api/reference/rest/v4/ValueInputOption)
