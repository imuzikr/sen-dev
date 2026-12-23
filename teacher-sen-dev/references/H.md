# H. Firebase와 Cloud Firestore

Cloud Firestore를 쓸 때 적용한다. Firebase Hosting만 사용하면 이 문항을 생략한다.

학생을 구분하거나 학급 가입을 제안하기 전에 [선택 전 점검](intent.md)에서 해당 사례를 먼저 확인한다.

Firebase 로그인과 저장 위치는 [처리위탁과 국외 이전](overseas-transfer.md)에서 따로 확인한다.

### Firestore 보안 규칙 작성 도움

**언제 물을까**　접근 범위가 정해진 뒤 작성 직전에만 한 번 제안한다. 앱 제작 승인과 함께 묻지 않는다. 이미 작성을 요청하거나 동의했다면 다시 묻지 않는다. 거절·보류·무응답이면 해당 파일만 작성하지 않는다. 승인된 화면과 연결 코드는 유지한다. 이미 적용된 규칙이 있다면 먼저 대조한다. 단순 개념 질문, 읽기 전용 검토, 관련 없는 서비스에는 제안을 붙이지 않는다.

예시　학생이 다른 사람의 글을 읽거나 고치지 못하도록 자료를 저장하는 곳에서도 권한을 제한합니다. 설정을 미루면 권한 확인 전까지 가상 자료로만 체험할 수 있습니다.

> 학생과 선생님이 볼 수 있는 자료를 정하는 보안 규칙을 복사해 붙여 넣을 수 있도록 파일로 만들어 드릴까요?

**파일과 위치**　`firestore.rules` · Firebase 콘솔 → Firestore Database → 규칙

**동의 후**　접근 가능한 코드·정책·스키마를 먼저 확인한다. 결정되지 않은 공개 범위 등 교사가 정할 일만 하나씩 묻는다. 구조가 없으면 개인정보와 키를 뺀 구조 정보만 요청한다. 임의로 이름을 정해 바로 적용할 파일을 만들지 않는다. 예시만 원하면 가상 구조와 적용 불가 사유를 표시한다.

기존 규칙과 앱의 실제 문서 경로, 로그인 사용자 ID, 작성자와 담당 반을 확인하는 근거를 대조한다. 기존 규칙을 확인한 경우 다른 경로의 제한과 필요한 동작을 보존한다. 전체 교체본과 일부 수정안을 구별한다. 기존 규칙을 모른 채 전체 덮어쓰기를 권하지 않는다. 일부 수정안에는 삽입 위치를 적고 단독으로 게시할 수 없다고 설명한다. H01~H07과 H12~H13으로 검토하고 가능한 경우 에뮬레이터에서 시험한다.

**전달**　형식을 다시 고르도록 묻지 않는다. 전체를 한 번에 복사할 수 있는 코드 아티팩트를 우선한다. 지원하지 않으면 코드 블록 하나에 전체를 담는다. 파일 생성도 가능하면 복사용 코드와 동일한 내용의 다운로드 파일을 함께 만들어 링크를 준다. 파일을 만들 수 없으면 그 한계를 알린다. 한 형식만 요청하면 그 선택을 따른다. 기존 작업 파일을 덮어쓰지 않는다. 복사할 내용에는 실행에 필요한 코드와 해당 언어의 주석만 담고 생략 기호·개인정보·비밀값은 넣지 않는다. 사용 위치, 허용·거부할 작업, 기존 설정 보존 방법과 미확인 범위는 코드 밖에서 짧게 설명한다.

**시험과 적용**　허용된 시험 환경에서 가상 학생 둘, 담당 교사와 다른 반, 비로그인 사용자의 허용·거부 결과를 확인한다. 작성, 시험, 실제 반영을 따로 보고한다. 파일 작성 동의로 게시·SQL 실행·운영 변경을 하지 않는다. 시험할 수 없다면 이유와 적용 전 확인할 항목을 밝힌다.

### Firebase App Check를 물을 때

등록한 앱에서 온 요청인지 판단하는 데 도움을 준다. 웹에서는 reCAPTCHA가 자동화 가능성을 평가할 수 있다. 설정만 하고 검증 강제를 켜지 않은 서비스, 자체 서버에서 토큰을 확인하지 않는 경로를 구분한다. 실제 서비스별 지원 범위와 정상 학생의 접속 지표를 먼저 확인한다. 실패·할당량 소진 시 보호를 풀어 계속 호출하지 않는다. 검증과 로그인, Firestore 규칙, AI 호출 한도는 서로 다른 검사다.

비용을 물으면 확인일과 해당 요금제만 설명한다. 2026-12-21 공식 자료 기준 App Check 자체는 무료이며 검증 제공자의 한도와 요금은 별도다. 웹용 reCAPTCHA의 일반 무료 범위는 조직의 여러 계정·사이트를 합산해 매월 평가 1만 건이다. 미결제 Essentials에서 초과 시 추가 평가가 거부되고 결제 연결 Premium에서는 10,001~100,000건 구간 월 8달러, 그 초과분 1,000건당 1달러다. 검증 결과 재사용과 갱신으로 평가 건수는 AI 호출 건수와 다르다. 실제 남은 양과 현재 공식 요금을 확인하기 전에 무료 이용을 보장하지 않는다.

## H01 운영 프로젝트에 테스트용 전체 허용 규칙이 남아 있나요?

중요 · Firestore 연결 · 기술 보안 · 확인 주체 에이전트

운영 프로젝트와 데이터베이스의 실제 게시 규칙을 확인합니다. 로컬 규칙 파일만으로 배포 상태를 확정하지 않습니다.

근거　교사개발자 안내서 2부 8장 109~110쪽 / [Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started)

## H02 비로그인 사용자에게 필요한 공개 자료 외의 접근을 거부하나요?

중요 · 클라이언트 직접 접근 · 기술 보안 · 확인 주체 에이전트

보호 컬렉션과 공개 컬렉션의 읽기·쓰기 조건을 나눠 검토합니다.

근거　교사개발자 안내서 2부 8장 110~111쪽 / [Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started)

## H03 로그인한 학생도 자기 비공개 문서만 다룰 수 있나요?

중요 · 학생 문서 · 기술 보안 · 확인 주체 에이전트

사용자 고유번호와 학급·승인 상태·소유권으로 조회·생성·수정·삭제를 따로 검사합니다. 제출 전용이면 자기 글이라도 조회·수정을 허용하지 않습니다. Firestore 접근 거부만으로 계정 생성이나 로그인이 차단된다고 보지 않습니다.

근거　교사개발자 안내서 2부 8장 111쪽 / [Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제29조 / [Cloud Firestore · 사용자별 접근 조건](https://firebase.google.com/docs/firestore/security/rules-conditions)

## H04 교사 역할과 담당 학급을 신뢰할 수 있는 정보로 확인하나요?

중요 · 교사용 컬렉션 · 기술 보안 · 확인 주체 에이전트

역할 정보의 변경 권한과 담당 학급 범위를 함께 확인합니다.

근거　교사개발자 안내서 2부 8장 107쪽, 8장 110~111쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started)

## H05 Firebase 웹 설정 키의 사용 범위와 서버 요청·서비스 계정 권한을 각각 제한했나요?

중요 · Firebase 웹 설정 키 또는 서버 SDK·Admin SDK · 기술 보안 · 확인 주체 에이전트

Firebase 전용 웹 설정 키는 브라우저에 둘 수 있습니다. 허용 API와 사용 제한을 확인하고 볼 수 없으면 미확인으로 보고합니다. 서비스 계정 비밀키와 AI API 키는 서버에만 둡니다. Firestore 규칙과 이를 우회하는 서버 SDK의 사용자 검사·IAM 권한을 따로 확인합니다.

근거　교사개발자 안내서 2부 7장 83쪽, 8장 107쪽 / [Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started) / [Firebase · 웹 설정 키의 용도와 API 제한](https://firebase.google.com/docs/projects/api-keys)

## H06 가상 계정별로 허용과 거부가 예상대로 동작하나요?

사용 전 · 규칙 시험 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

에뮬레이터 등 허용된 환경에서 F04~F06을 실행합니다. 같은 시험을 반복하지 말고 규칙별 결과를 연결합니다.

근거　교사개발자 안내서 2부 8장 116쪽 / [Firebase Security Rules 단위 시험](https://firebase.google.com/docs/rules/unit-tests)

## H07 시험한 규칙 버전이 대상 프로젝트에 적용되었나요?

사용 전 · 출시·규칙 변경 · 기술 보안 · 확인 주체 에이전트

게시 시점과 규칙 버전을 비교하고 다른 DB나 파일 저장소가 있다면 권한 확인 범위를 따로 기록합니다.

근거　교사개발자 안내서 2부 8장 109~111쪽 / [Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started)

## H08 학생이 동시에 제출할 때 마지막 쓰기로 앞선 변경이 사라지지 않나요?

중요 · 같은 문서·정원·합계 갱신 · 기술 보안 · 확인 주체 에이전트

현재 값을 읽어 결정할 때는 트랜잭션 등으로 조건 확인과 변경을 함께 보호합니다. 함께 성공해야 하는 여러 쓰기는 원자적으로 처리하는지 확인하고 정원 마지막 한 자리에 두 요청이 겹치는 상황을 시험합니다.

근거　[Cloud Firestore 트랜잭션과 일괄 쓰기](https://firebase.google.com/docs/firestore/manage-data/transactions)

## H09 같은 제출을 다시 보내거나 트랜잭션이 재실행돼도 기록이나 점수가 한 번만 반영되나요?

중요 · 저장 요청 재시도 · 기술 보안 · 확인 주체 에이전트

제출 단위의 안정적인 문서 식별자와 기존 처리 여부 확인을 대조합니다. 재실행될 수 있는 트랜잭션 내부에서 알림·AI 호출 등 외부 작업이 반복되지 않도록 분리됐는지 봅니다.

근거　[Cloud Firestore 트랜잭션과 일괄 쓰기](https://firebase.google.com/docs/firestore/manage-data/transactions)

## H10 기기에만 남은 변경과 서버에 반영된 제출을 구별하나요?

중요 · 오프라인·연결 복구 · 기술 보안 · 확인 주체 에이전트

오프라인 트랜잭션 실패와 일반 쓰기의 동기화 대기를 나누어 봅니다. 서버 확인 전에는 제출 완료로 표시하지 않고, 재접속 뒤 같은 문서의 변경 충돌과 최종 내용을 확인합니다.

근거　[Cloud Firestore 오프라인 동작과 동기화](https://firebase.google.com/docs/firestore/manage-data/enable-offline) / [Cloud Firestore 트랜잭션과 일괄 쓰기](https://firebase.google.com/docs/firestore/manage-data/transactions)

## H11 여러 학생이 같은 시각에 제출해도 기록과 집계가 일치하고 지연이나 오류를 알아볼 수 있나요?

사용 전 · 학급 동시 저장 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

허용된 시험 환경에서 예상 학급 규모의 고유 제출과 반복 요청을 섞습니다. 제출별 원문, 점수 합계, 완료 표시, 재시도 한도와 대기 시간을 대조합니다. 에뮬레이터 결과만으로 운영 성능을 확정하지 않습니다.

근거　[Cloud Firestore 쓰기 경합과 운영 권고](https://firebase.google.com/docs/firestore/best-practices) / [Cloud Firestore 트랜잭션과 일괄 쓰기](https://firebase.google.com/docs/firestore/manage-data/transactions)

## H12 학생에게 읽기가 허용된 문서에 교사 메모·신고자·불필요한 이메일이 포함되나요?

중요 · 공유 문서 · 기술 보안 · 확인 주체 에이전트

Firestore 규칙의 읽기 단위는 문서입니다. 가상 학생이 받는 전체 문서를 확인하고 비공개 자료는 권한이 분리된 문서로 관리합니다. 서버를 거치면 응답 필드와 원본 직접 접근을 모두 확인합니다.

근거　[Firebase · 문서 읽기와 필드 변경 제한](https://firebase.google.com/docs/firestore/security/rules-fields) / [Firebase Security Rules 단위 시험](https://firebase.google.com/docs/rules/unit-tests)

## H13 학생이 작성자·학급·역할·검토 상태를 임의로 지정하거나 변경할 수 없나요?

중요 · 문서 쓰기 · 기술 보안 · 확인 주체 에이전트

생성 시 허용 키·필수값과 소유자를 검사하고 수정 시 변경 허용 필드와 자료형을 검증합니다. 정상 수정과 보호 필드 추가·변경·삭제 거부를 분리 환경에서 대조합니다. 서버 SDK는 H05도 적용합니다.

근거　[Firebase · 문서 읽기와 필드 변경 제한](https://firebase.google.com/docs/firestore/security/rules-fields) / [Firebase Security Rules 단위 시험](https://firebase.google.com/docs/rules/unit-tests)

## H14 하위 컬렉션과 연결된 기록도 정해진 기준으로 처리되나요?

사용 전 · 글 삭제·보유 종료 · 기술 보안 · 확인 주체 에이전트

SDK로 상위 문서만 삭제하면 하위 문서가 남을 수 있습니다. 가상 답변·알림·색인·첨부를 추적하고 부분 실패 후 재시도와 별도 보존 자료의 권한·만료를 확인합니다. 콘솔과 실제 앱의 삭제 경로를 구분합니다.

근거　[Firebase · 문서와 하위 컬렉션 삭제](https://firebase.google.com/docs/firestore/manage-data/delete-data) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제21조

## H15 숨긴 글의 내용이 이전 경로나 파생 자료에서 노출되지 않나요?

중요 · 게시물 숨김·삭제 · 기술 보안 · 확인 주체 에이전트

O06과 함께 가상 학생의 문서 직접 읽기, 검색 결과, 알림, 북마크 및 재접속을 확인합니다. 공개 해제 뒤 내용 미노출과 담당 교사의 허용된 검토를 함께 시험합니다.

근거　[Cloud Firestore Security Rules 및 서버 SDK](https://firebase.google.com/docs/firestore/security/get-started) / [Firebase Security Rules 단위 시험](https://firebase.google.com/docs/rules/unit-tests) / [Cloud Firestore 오프라인 동작과 동기화](https://firebase.google.com/docs/firestore/manage-data/enable-offline)

## H16 App Check 검증은 필요한 서비스와 자체 서버에 실제 적용되나요?

중요 · Firebase App Check 사용·검토 시 · 기술 보안 · 확인 주체 에이전트

어떤 Firebase 서비스에서 검증을 강제하는지와 자체 서버의 토큰 검사를 구분합니다. 모의 검증 실패·한도 소진 시 보호 작업이 허용되지 않는지, 정상 검증 후에도 로그인·권한·사용량을 따로 검사하는지 봅니다.

교사에게 설명할 때　검증을 통과해도 우리 반 학생인지와 AI 사용 한도를 따로 확인해야 해요.

근거　[Firebase App Check 적용과 한계](https://firebase.google.com/docs/app-check) / [자체 서버에서 App Check 검증](https://firebase.google.com/docs/app-check/custom-resource-backend) / [웹용 reCAPTCHA와 검증 갱신](https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider) / [Google 검증 요금과 조직 단위 한도](https://docs.cloud.google.com/recaptcha/docs/billing-information)
