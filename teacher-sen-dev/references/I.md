# I. Supabase

외부에 노출하는 스키마와 서버 전용 접근을 나누어 본다. 정책 선언만으로 실제 접근 결과를 확정하지 않는다.

### Supabase RLS 정책 작성 도움

**언제 물을까**　접근 범위가 정해진 뒤 작성 직전에만 한 번 제안한다. 앱 제작 승인과 함께 묻지 않는다. 이미 작성을 요청하거나 동의했다면 다시 묻지 않는다. 거절·보류·무응답이면 해당 파일만 작성하지 않는다. 승인된 화면과 연결 코드는 유지한다. 이미 적용된 규칙이 있다면 먼저 대조한다. 단순 개념 질문, 읽기 전용 검토, 관련 없는 서비스에는 제안을 붙이지 않는다.

예시　학생이 다른 사람의 글을 읽거나 고치지 못하도록 자료를 저장하는 곳에서도 권한을 제한합니다. 설정을 미루면 권한 확인 전까지 가상 자료로만 체험할 수 있습니다.

> Supabase에서 글마다 접근을 제한하는 설정(RLS)을 적용할 명령문(SQL)을 한 번에 복사해 붙여 넣을 수 있게 작성해 드릴까요?

**파일과 위치**　`supabase-rls.sql` · Supabase 대시보드 → SQL Editor

**동의 후**　접근 가능한 코드·정책·스키마를 먼저 확인한다. 결정되지 않은 공개 범위 등 교사가 정할 일만 하나씩 묻는다. 구조가 없으면 개인정보와 키를 뺀 구조 정보만 요청한다. 임의로 이름을 정해 바로 적용할 파일을 만들지 않는다. 예시만 원하면 가상 구조와 적용 불가 사유를 표시한다.

SQL은 데이터베이스에 내리는 명령문이다. RLS는 자료 한 줄마다 접근 권한을 정한다. 테이블 생성이 필요한지 먼저 확인하고 기존 테이블은 재생성하지 않는다. 실제 스키마·테이블·열 이름과 자료형, 로그인 사용자와 작성자 연결, 담당 반 근거, 기존 권한과 정책을 확인한다. 요청한 작업에 필요한 권한만 제안한다. 기존 허용 정책과 새 정책의 결합, RLS 활성화 영향과 재실행 시 충돌을 살핀다. 기존 정책을 임의로 삭제하거나 전체 허용으로 바꾸지 않는다. I01~I07로 검토하고 관리자 화면의 성공만으로 학생 권한을 판정하지 않는다.

**전달**　형식을 다시 고르도록 묻지 않는다. 전체를 한 번에 복사할 수 있는 코드 아티팩트를 우선한다. 지원하지 않으면 코드 블록 하나에 전체를 담는다. 파일 생성도 가능하면 복사용 코드와 동일한 내용의 다운로드 파일을 함께 만들어 링크를 준다. 파일을 만들 수 없으면 그 한계를 알린다. 한 형식만 요청하면 그 선택을 따른다. 기존 작업 파일을 덮어쓰지 않는다. 복사할 내용에는 실행에 필요한 코드와 해당 언어의 주석만 담고 생략 기호·개인정보·비밀값은 넣지 않는다. 사용 위치, 허용·거부할 작업, 기존 설정 보존 방법과 미확인 범위는 코드 밖에서 짧게 설명한다.

**시험과 적용**　허용된 시험 환경에서 가상 학생 둘, 담당 교사와 다른 반, 비로그인 사용자의 허용·거부 결과를 확인한다. 작성, 시험, 실제 반영을 따로 보고한다. 파일 작성 동의로 게시·SQL 실행·운영 변경을 하지 않는다. 시험할 수 없다면 이유와 적용 전 확인할 항목을 밝힌다.

### Supabase에서 자동 입력을 줄일 때

가입·로그인·비밀번호 재설정 양식은 Supabase Auth에서 Turnstile 또는 hCaptcha를 연동할 수 있다. 선택한 인증 방식에서 실제 적용되는지 본다. 인증 경로별 IP 한도가 학교 공용망에 미치는 영향도 확인한다. CAPTCHA가 앱 전체의 요청을 자동 검증하지는 않는다. 보호할 Edge Function은 필요할 때 서버에서 검증하고, 로그인·RLS·함수 사용량을 별도로 확인한다.

2026-12-21 기준 Cloudflare Turnstile 무료 요금제는 검증 요청 수 제한 없이 계정당 위젯 20개, 위젯당 호스트 이름 10개까지 지원한다. Supabase 서버 함수 사용량과 AI 요금, 별도 한도 관리 서비스는 따로 계산한다. 다른 제공자에 같은 무료 조건을 적용하지 않는다. 비용 문의 시 최신 공식 자료와 실제 요금제를 먼저 확인한다.

## I01 외부에 노출되는 모든 테이블에서 행 수준 보안인 RLS가 활성화되어 있나요?

중요 · Data API 사용 · 기술 보안 · 확인 주체 에이전트

실제 노출 스키마와 테이블별 RLS 상태를 대조합니다. SQL로 만든 표는 RLS를 직접 켜야 합니다. 운영 설정을 볼 수 없다면 확인 경로를 안내합니다.

근거　교사개발자 안내서 2부 8장 112~113쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security) / [Supabase · Data API 보호와 테이블별 RLS](https://supabase.com/docs/guides/api/securing-your-api)

## I02 익명 사용자와 로그인 사용자의 작업 권한이 필요한 범위에 한정되나요?

중요 · 테이블 권한 · 기술 보안 · 확인 주체 에이전트

역할별 테이블 권한과 행 정책을 함께 살피고 불필요하게 허용된 작업을 표시합니다.

근거　교사개발자 안내서 2부 8장 112~113쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security)

## I03 학생이 자기 행만 조회하도록 정책이 적용되나요?

중요 · 개인 기록 조회 · 기술 보안 · 확인 주체 에이전트

인증한 사용자와 소유자 조건을 확인하고 공동 공개 행은 별도 범위로 구분합니다.

근거　교사개발자 안내서 2부 8장 112~113쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제29조

## I04 작성·수정·삭제 시 다른 사람의 행을 바꾸거나 소유권을 넘길 수 없나요?

중요 · 학생 기록 쓰기 · 기술 보안 · 확인 주체 에이전트

작업별 정책에서 기존 행 조건과 새 값의 소유자 검사를 구분합니다.

근거　교사개발자 안내서 2부 8장 112~113쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security)

## I05 교사 정책이 소속 학교와 담당 학급까지 제한하나요?

중요 · 교사 관리 권한 · 기술 보안 · 확인 주체 에이전트

역할 정보의 근거와 변경 권한을 확인하고 무관한 학급이 제외되는지 검토합니다.

근거　교사개발자 안내서 2부 8장 107쪽, 8장 112쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security)

## I06 RLS를 우회하는 비밀 키가 서버 안에서만 사용되나요?

중요 · 서버 권한 키 · 기술 보안 · 확인 주체 에이전트

publishable 키(예전 anon)와 RLS를 우회하는 secret 키(예전 service_role)를 구분하고, secret 키가 서버에만 있는지와 서버의 별도 권한 검사를 확인합니다. 키 값은 적지 않습니다.

근거　교사개발자 안내서 2부 7장 95쪽, 8장 112쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security) / [Supabase · API 키 종류(publishable·secret)](https://supabase.com/docs/guides/api/api-keys)

## I07 운영 대상의 정책 버전과 가상 계정 시험 결과를 확인했나요?

사용 전 · 출시·정책 변경 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

F04~F06의 결과를 테이블과 작업별로 연결합니다. 관리자 계정에서만 성공한 결과는 학생 권한의 증거로 쓰지 않습니다.

근거　교사개발자 안내서 2부 8장 113쪽, 8장 116쪽 / [Supabase 행 수준 보안과 권한](https://supabase.com/docs/guides/database/postgres/row-level-security)

## I08 같은 활동의 중복 요청을 데이터베이스에서도 구분하나요?

중요 · 중복 제출 제한 · 기술 보안 · 확인 주체 교사와 에이전트

한 번만 제출하는 활동과 여러 번 제출하는 활동을 구분합니다. 제출자를 포함한 업무상 고유 조건이나 요청 ID에 적절한 고유 제약과 필수값 조건이 있는지 확인합니다. 정당한 재제출을 막지 않습니다.

교사 판단 후보　같은 학생이 다시 제출하면 이전 답도 남길까요?

여러 번 제출한 답 중 남길 답을 정해요. 버튼을 실수로 두 번 눌렀을 때는 한 번만 저장해요.

선택 예　모두 / 마지막 답만 / 미정

근거　[PostgreSQL 고유 제약과 필수값 조건](https://www.postgresql.org/docs/current/ddl-constraints.html)

## I09 답안 저장 뒤 점수 갱신이 실패해도 일부만 남지 않나요?

중요 · 여러 행·테이블에 나누어 저장 · 기술 보안 · 확인 주체 에이전트

한 번에 성공해야 하는 변경을 하나의 트랜잭션으로 처리하는지 확인합니다. 분리된 환경에서 중간 실패를 모의하고 관련 행이 함께 취소되었는지 대조합니다.

근거　[PostgreSQL 트랜잭션](https://www.postgresql.org/docs/current/tutorial-transactions.html) / [Supabase 데이터베이스 함수](https://supabase.com/docs/guides/database/functions)

## I10 두 요청이 같은 기록을 고치거나 마지막 자리를 신청해도 앞선 변경을 보호하나요?

중요 · 동시 수정·선착순 처리 · 기술 보안 · 확인 주체 에이전트

조건부 갱신, 버전 확인 또는 적절한 동시성 제어를 검토합니다. 두 가상 요청의 성공 건수와 실제 남은 수량을 대조하고 충돌한 사용자에게 재확인 경로를 안내합니다.

근거　[PostgreSQL 트랜잭션 격리와 동시 변경](https://www.postgresql.org/docs/current/transaction-iso.html)

## I11 요청이 몰리거나 응답이 끊겨도 학생별 제출 결과를 확인할 수 있나요?

사용 전 · 학급 동시 접속·저장 실패 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

예상 인원의 가상 제출과 응답 유실을 시험해 누락·중복, 지연, 연결 한도와 실패 안내를 기록합니다. 성공 여부가 불명확하면 같은 제출 건을 확인한 뒤 재시도합니다.

근거　[Supabase 연결 방식과 연결 관리](https://supabase.com/docs/guides/database/connecting-to-postgres) / [PostgreSQL 고유 제약과 필수값 조건](https://www.postgresql.org/docs/current/ddl-constraints.html)

## I12 자동화 방지와 학생별 데이터 권한·호출 한도를 따로 확인했나요?

중요 · Supabase 인증·서버 함수에서 자동화 방지 검토 시 · 기술 보안 · 확인 주체 에이전트

Supabase Auth의 CAPTCHA 적용 경로와 인증 요청 제한을 확인합니다. 서버 함수에서는 필요한 경우 별도 검증을 수행합니다. 검증 성공 후에도 다른 학생 자료는 RLS로, 초과 AI 호출은 서버에서 거부하는지 봅니다.

교사에게 설명할 때　가입 때 자동 입력을 걸러도 로그인한 사람이 AI를 계속 부를 수 있어요. 로그인한 뒤의 사용량도 확인해요.

근거　[Supabase Auth CAPTCHA](https://supabase.com/docs/guides/auth/auth-captcha) / [Supabase 인증 요청 제한](https://supabase.com/docs/guides/auth/rate-limits) / [Supabase Edge Functions 사용량 제한](https://supabase.com/docs/guides/functions/examples/rate-limiting) / [Cloudflare Turnstile 무료 범위](https://developers.cloudflare.com/turnstile/plans/) / [Supabase Edge Functions 요금](https://supabase.com/docs/guides/functions/pricing) / [Turnstile 서버 검증](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/)
