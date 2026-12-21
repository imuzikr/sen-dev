# J. AI 모델 API와 교육적 판단

수업용 Gemini API 요청이면 J01·J02와 수업용 Gemini API 지침을 먼저 적용한다. 제품별 이용 조건을 확인하기 전에는 키를 요청하거나 호출하지 않는다. 코드 작성에만 쓴 AI는 B09를 본다. 다른 API는 해당 제품의 공식 약관을 확인한다.

[학교 서비스와 제품별 확인](platforms.md)에서 실제 사용하는 기능만 고른다.

Gemini API를 수업에 쓰려 한다면 [수업용 Gemini API](gemini.md)를 먼저 읽고 연결을 중단한다.

### AI가 작동하는데 바로 배포해도 되는지 물을 때

**첫 답**　학생에게 키가 전달되는지 확인할 때까지 AI 기능의 공개를 보류한다. 서버 함수의 역할과 해당 서비스의 등록 경로만 먼저 알려 준다. 노출 정황은 K13, 수업용 Gemini API는 중단 지침을 우선한다. 연결 전에는 제품·대상별 조건을 확인한다. 제품이나 대상이 불분명해도 안전한 보관 원리는 설명할 수 있다. 일반 첫 답은 2~4문장을 목표로 한다. 두 서비스를 비교할 때에는 등록 위치를 한 줄씩만 안내하고 세부 설정과 시험 목록은 선택 뒤에 설명한다. 필수 경고는 생략하지 않는다. 결정을 바꾸는 질문만 하나까지 한다.

**등록 방법**　대시보드에 직접 입력할 값은 대화·문서에 받지 않는다. 실제 서버 코드가 읽는 변수 이름을 사용한다. 환경 변수는 코드 밖에서 설정하는 값이다. 등록만 해서는 HTML에서 직접 보내던 AI 요청이 서버로 옮겨지지 않는다.

- Vercel은 프로젝트 → Environment Variables에서 운영용 키를 Production에 지정하고 비밀값(Secret)으로 관리한다. Preview와 Development에는 운영 키를 쓰지 않는다.
- Netlify는 Project configuration → Environment variables에서 운영 배포에 설정한다. 범위를 선택할 수 있으면 Functions를 포함하고 불필요한 범위는 제외한다. 범위를 제한할 수 없으면 빌드 결과와 미리보기 노출을 별도로 확인한다.
- 변경 후 새 배포에 반영한다. 공개 전 서버의 사용자 확인, 요청 횟수·비용 제한까지 확인한다. 검증 전에 실제 유료 호출이나 배포를 하지 않는다.

**예시**　“아직 학생에게 공개하지 마세요. 학생은 질문만 보내고 서버가 키로 AI에 요청해야 해요. Vercel은 프로젝트의 Environment Variables, Netlify는 Project configuration의 Environment variables에 등록해요. 등록해도 앱 코드가 저절로 바뀌지 않으니 키는 여기 보내지 마세요. 지금은 코드를 못 봐서 제가 학생 기기로 키가 전달되는지 확인해야 해요.”

**원리를 물으면**　Node.js에서 `process.env`는 설정을 읽는 객체다. 서버 함수 안에서 `process.env.AI_API_KEY`처럼 읽는다. 함수 이름이나 보안 장치로 설명하지 않는다. 다른 실행 환경에서는 해당 서비스의 서버 전용 방법을 확인한다. Secret을 선택해도 브라우저용 코드에 값을 넣는 설정이나 키를 그대로 돌려주는 응답이 있으면 위험하다. Firebase 웹 설정 키의 경우 H05를 따로 본다.

### 매크로와 비용을 물을 때

자동화 프로그램은 학생 대신 같은 일을 빠르게 반복할 수 있다. “키를 숨겨도 누군가 앱으로 질문을 계속 보내면 비용이 생겨요. 서버가 사용량을 먼저 확인하고 한도를 넘긴 요청은 AI에 보내지 않도록 해요.” 질문과 관련된 내용만 먼저 말한다.

1. 서버에서 로그인 필요 여부와 실제 요청자·학급·작업 권한(F02)을 확인한다. 화면의 버튼 제한, CORS, 인증이나 봇 검증 성공만 믿지 않는다. 로그인 필수 기능은 화면 밖에서 보낸 미인증 요청도 거부한다. 별도 인증 없는 활동은 개인을 추적할 정보를 새로 모으기 전에 활동·전체 한도와 대안을 검토한다.
2. 학생별 짧은 시간·하루 횟수와 초기화 시점, 동시 처리 수, 최대 입력 길이·출력량, 전체 비용 한도를 구분한다. 예산·수업 횟수와 서비스 제한을 먼저 살핀다. 한도·시간을 법정 기준처럼 정하지 않는다. 같은 요청 재전송은 진행 상태나 기존 결과를 확인하고, 새 요청은 각각 사용량에 포함한다.
3. 여러 창·동시 요청을 처리하는 서버끼리 같은 기록을 쓰고, 남은 한도 확인과 사용분 예약을 한 번에 처리한다. 요청 중단·완료·실패 시 중복 차감과 무제한 재시도를 막는다. 유료 호출 직전에 중지 상태도 확인한다. 거부하면 그 요청의 모의 AI 호출이 0회여야 한다. 거부 이유와 재시도 가능 시점을 쉽게 알린다.
4. 반복 위험이 있을 때만 서비스에 맞는 검증을 검토한다. Firebase는 H16, Supabase는 I12, 비용과 긴급 중단은 L14·L17을 본다. 학생의 이용이 어려워지면 대체 활동을 제공한다. 정상 계정의 자동 사용은 검증을 통과할 수도 있다.

## J01 어떤 AI 제품을 쓰고 누가 이 앱을 이용하나요?

중요 · AI 연동 구상 · 설계 권고 · 확인 주체 교사와 에이전트

제품·요금제·사용자·사용 목적과 학생이 쓰는 앱의 범위를 먼저 봅니다. 학생용 앱의 교사 전용 기능과 별도의 성인 전용 준비 도구를 구별합니다. 이미 알려진 내용은 묻지 않습니다.

교사 판단 후보　학생도 이 앱을 쓰나요, 아니면 선생님만 쓰나요?

AI가 들어간 앱을 쓰는 사람을 구분해요. 제품에 따라 학생의 나이 때문에 쓰지 못할 수 있어요.

선택 예　학생도 사용 / 선생님만 / 미정

근거　교사개발자 안내서 2부 9장 120~124쪽 / 교사개발자 안내서 3부 1장 8쪽

## J02 이 앱을 이용할 사람의 나이가 서비스의 이용 조건에 맞나요?

중요 · AI 기능 제공 · 서비스 약관 · 확인 주체 에이전트

수업용 Gemini API 요청은 연결을 멈추고 이유를 설명합니다. 만 18세 미만 대상이거나 이용 가능성이 큰 앱은 교사 계정이나 서버를 거쳐도 진행하지 않으며, 성인 교사 전용 도구의 보류는 이 스킬의 원칙입니다. 다른 AI도 연령 기준과 보호자 동의 필요 여부를 확인하고 공식 조건과 확인일을 기록합니다.

교사에게 설명할 때　OpenAI 서비스 계약 제3.3(c)항이 적용되면 미성년자의 서비스 이용에는 부모 또는 보호자 동의가 필요하다. 한국 개인정보 처리 근거와 J04의 아동 개인정보 보관 조건도 따로 확인한다.

근거　교사개발자 안내서 2부 9장 130쪽 / 교사개발자 안내서 3부 부록 A 35쪽 / [Google Gemini API 추가 약관 · Age Requirements](https://aistudio.google.com/docs/terms#age-requirements) 2026-03-23 시행 · 2026-12-21 확인 / 한국교육과정평가원 · 수업 및 평가를 위한 생성형 AI 활용 가이드라인(연구자료 ORM 2025-112) / [OpenAI 서비스 계약 제3.3(c)항](https://openai.com/policies/services-agreement/)

## J03 최종 요청에 학생 이름이나 불필요한 기록이 함께 들어가나요?

중요 · 모델에 요청 전송 · 기술 보안 · 확인 주체 에이전트

가상 입력으로 본문, 대화 이력, 파일, 메타데이터와 자동 추가 정보를 대조합니다. 외부 전송 없이 요청 구성 단계에서 확인합니다.

근거　교사개발자 안내서 2부 9장 130쪽 / 교사개발자 안내서 3부 1장 9쪽, 부록 H 69쪽

## J04 입력과 출력이 학습이나 서비스 개선에 쓰이나요? 얼마나 보관하나요?

중요 · 외부 AI 처리 · 학교 확인 · 확인 주체 학교와 에이전트

계약·모델·요금제별 학습 이용, 로그 보관·삭제를 따로 봅니다. OpenAI API에서 만 13세 미만이거나 해당 지역의 디지털 동의 연령 미만인 아동의 개인정보는 사전 승인과 데이터 미보관 설정(ZDR) 적용을 먼저 확인합니다. 연령 기준이나 적용 여부가 불분명하면 개인정보 전송을 보류합니다.

근거　교사개발자 안내서 2부 9장 130~131쪽 / 교사개발자 안내서 3부 1장 14쪽 / [OpenAI · 미성년자용 API 안전 지침](https://developers.openai.com/api/docs/guides/safety-checks/under-18-api-guidance) OpenAI 사용 시 / [OpenAI · API 데이터 보관과 Zero Data Retention](https://developers.openai.com/api/docs/guides/your-data) OpenAI 사용 시 / [Anthropic · 상업용 제품의 입력·출력과 모델 학습](https://privacy.claude.com/en/articles/7996868) Claude 사용 시

## J05 AI 제공자와 중계 서비스가 어디에서 어떤 역할로 처리하나요?

중요 · 학생 정보 외부 전달 가능 · 학교 확인 · 확인 주체 학교와 에이전트

C06~C08에서 같은 제공 경로를 검토했다면 결과를 재사용합니다. 모델이나 지역이 바뀌면 계약과 운영 설정을 다시 대조합니다.

근거　교사개발자 안내서 3부 1장 9쪽, 1장 14쪽, 2장 24~25쪽 / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제17조·제26조·제28조의8

## J06 키는 서버 환경 변수나 비밀 관리 서비스에 두고 서버에서만 읽나요?

중요 · 비밀 API 키 사용 · 기술 보안 · 확인 주체 에이전트

서버의 키 사용부터 브라우저 전달까지 따라갑니다. VITE_·NEXT_PUBLIC_, next.config.js의 env, 빌드 설정과 응답·오류·로그를 검사합니다. process.env 표기만으로 판정하지 않습니다. K01·K02·K04와 J07·J23을 연결합니다.

교사에게 설명할 때　서버 함수는 배포 서비스의 컴퓨터에서 실행되는 코드예요. 학생이 질문을 보내면 서버가 키를 사용해 AI에 요청하고 답변만 돌려줘요. 학생 기기로 키가 전달되면 다른 사람이 선생님 비용으로 사용할 수 있어요.

근거　교사개발자 안내서 2부 5장 53쪽, 9장 130쪽 / [OpenAI API 키 보호 권고](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) / [Vite · 환경 변수와 VITE_ 접두사](https://vite.dev/guide/env-and-mode) Vite 사용 시 / [Next.js · 환경 변수와 NEXT_PUBLIC_ 접두사](https://nextjs.org/docs/app/guides/environment-variables) Next.js 사용 시 / [Node.js process.env 객체](https://nodejs.org/api/process.html#processenv) / [Next.js 설정 파일의 env와 브라우저 노출](https://nextjs.org/docs/app/api-reference/config/next-config-js/env)

## J07 서버가 요청자 자격과 사용량을 확인하나요?

중요 · 사용자 요청으로 유료 호출 · 기술 보안 · 확인 주체 에이전트

유료 요청 전에 서버가 요청자 자격, 짧은 시간과 하루 단위의 개인별 횟수, 동시 처리 수, 입력 길이와 최대 출력량을 검사하는지 확인합니다. 전체 비용 상한과 중단 수단은 L14·L17과 대조합니다.

근거　교사개발자 안내서 2부 9장 126쪽, 9장 132쪽 / 교사개발자 안내서 3부 부록 E 52~53쪽 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP API 자원 사용 제한](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## J08 모델이 답변에 드러내면 안 되는 자료를 지식 파일이나 지침에 넣었나요?

중요 · 지식 파일·시스템 지침 · 설계 권고 · 확인 주체 교사와 에이전트

자료별 공개 범위와 검색 권한을 확인합니다. 비밀값은 모델 입력에서 제외하고 거절 지시문만으로 비공개를 보장하지 않습니다.

교사 판단 후보　어떤 자료를 반 전체에 보여 줘도 될까요?

AI가 참고할 자료를 골라요. 자료에 들어 있는 친구의 글이 답변에 보일 수 있어요.

선택 예　공개 자료만 / 직접 고르기 / 미정

근거　교사개발자 안내서 2부 9장 130쪽 / 교사개발자 안내서 3부 부록 A 35쪽

## J09 전송 직전에 무엇을 보내고 무엇을 쓰지 말아야 하는지 학생이 알 수 있나요?

사용 전 · 학생 직접 입력 · 설계 권고 · 확인 주체 에이전트

이름, 연락처, 타인의 사정 등 입력하면 안 되는 예와 전송처를 학생 눈높이로 미리 안내했는지 봅니다.

근거　교사개발자 안내서 2부 9장 130쪽 / 교사개발자 안내서 3부 1장 15쪽 / 한국교육과정평가원 · 수업 및 평가를 위한 생성형 AI 활용 가이드라인(연구자료 ORM 2025-112)

## J10 오류, 편향, 연령에 맞지 않는 표현을 누가 언제 검토하고 고치나요?

사용 전 · 생성 답변·피드백 · 설계 권고 · 확인 주체 교사

학생의 첫 시도, 교사 검토, 전달·수정 순서를 정합니다. 재생성한 결과도 검토 범위에 포함합니다.

교사 판단 후보　AI가 쓴 글을 학생에게 보여 주기 전에 누가 읽어 볼까요?

AI가 쓴 답을 학생에게 보여 주기 전에 살펴봐요. 틀린 내용이나 다른 학생의 정보가 섞일 수 있어요.

선택 예　담당 교사 / 함께 가르치는 교사 / 미정

근거　교사개발자 안내서 2부 9장 127~129쪽 / 교사개발자 안내서 3부 부록 A 34~35쪽

## J11 학생에게 영향을 주는 결정을 누가 최종 확정하며 이의는 어떻게 검토하나요?

중요 · 평가·배정·중대한 자동 결정 · 설계 권고 · 확인 주체 학교와 교사

교사의 실질적 검토와 수정 권한을 확인합니다. 개인정보로 전적으로 자동화된 결정을 하면 법 적용 요건과 권리 대응을 학교가 검토합니다.

교사 판단 후보　평가할 때 AI가 어떤 일을 도우면 좋을까요?

AI가 도울 일과 선생님이 할 일을 정해요. 중요한 평가 결과는 선생님이 직접 검토하고 정해요.

선택 예　문장 정리 / 의견 초안 / 사용 안 함

근거　교사개발자 안내서 2부 9장 128쪽 / 교사개발자 안내서 3부 부록 I 73쪽 / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제37조의2

## J12 응답 지연, 오류, 중복 제출 때 추가 과금과 수업 중단을 줄일 수 있나요?

사용 전 · API 연동 시험 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

모의 응답으로 재시도 횟수, 중복 요청 방지, 입력 보존 범위와 AI 없이 이어갈 활동을 확인합니다.

근거　교사개발자 안내서 2부 9장 131~132쪽 / 교사개발자 안내서 3부 부록 E 53쪽

## J13 늦게 도착한 AI 답변이 다른 학생이나 수정 전 글에 잘못 연결되지 않나요?

중요 · 동시·연속 AI 요청 · 기술 보안 · 확인 주체 에이전트

가상 학생 두 명과 같은 글의 서로 다른 버전으로 응답 순서를 뒤집어 봅니다. 서버가 요청자, 제출 건과 버전을 대조하고 취소된 결과나 오래된 결과가 최신 글을 덮지 않는지 확인합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / 교사개발자 안내서 3부 부록 H 69쪽

## J14 같은 제출을 다시 눌러도 처리 중인 작업이 또 시작되거나 결과가 두 번 저장되지 않나요?

중요 · AI 중복 요청·응답 유실 · 기술 보안 · 확인 주체 에이전트

같은 제출의 재전송과 매번 새로운 자동 요청을 구분합니다. 서버에서 사용자·활동·요청 ID별 진행과 저장 결과를 확인합니다. 외부 처리 여부가 불명확하면 무조건 재호출하지 않습니다. 내부 중복 방지만으로 외부 과금이 한 번이라고 보장하지 않습니다.

근거　[OWASP API 자원 사용 제한](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) / [OpenAI API 사용량 제한 예시](https://developers.openai.com/api/docs/guides/rate-limits)

## J15 재시도할 수 있는 오류를 구분하고 재시도 횟수와 총 대기 시간을 제한하나요?

중요 · AI 호출 제한·일시 오류 · 기술 보안 · 확인 주체 에이전트

선택한 공급자의 응답 지침과 SDK 자체 재시도를 확인합니다. 일시 오류는 대기를 점차 늘리고, 권한 오류나 소진된 예산에는 반복 호출을 멈춥니다. J12의 모의 오류 시험을 재사용합니다.

근거　[Gemini API 일시 오류와 재시도 예시](https://ai.google.dev/gemini-api/docs/troubleshooting) / [OpenAI API 사용량 제한 예시](https://developers.openai.com/api/docs/guides/rate-limits)

## J16 학급 전체가 한꺼번에 요청할 때 기다리는 학생도 수업을 이어 갈 수 있나요?

사용 전 · 학급 동시 AI 사용 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

실제 유료 호출 없이 학교 공용망의 정상적인 동시 요청과 개인의 반복 요청을 섞어 지연을 모의합니다. J07의 한도, 대기열 상한, 취소와 대체 활동을 확인하고 학생별 최종 결과와 오류 안내를 대조합니다.

근거　교사개발자 안내서 2부 9장 132쪽 / [OpenAI API 사용량 제한 예시](https://developers.openai.com/api/docs/guides/rate-limits) / [OWASP API 자원 사용 제한](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## J17 글이나 파일 속 지시문이 수업 규칙이나 도구 실행 권한을 바꿀 수 있나요?

중요 · 학생 입력·첨부·검색 자료를 AI에 전달 · 기술 보안 · 확인 주체 에이전트

신뢰한 지시와 외부 자료가 구분되는지 확인합니다. 가상 문서의 상충하는 요청에도 공개 범위와 실행 권한이 유지되는지 모의 시험하고 프롬프트 문구만으로 안전을 확정하지 않습니다.

근거　[OWASP AI 입력 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)

## J18 다른 학생이나 학급의 대화와 자료가 AI의 답변 근거에 섞이지 않나요?

중요 · 대화 기록·검색·공유 메모리 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

서로 다른 가상 계정에 구별되는 예문을 넣고 검색 결과, 캐시, 대화 이력과 최종 요청의 분리 여부를 확인합니다. J13의 응답 연결 시험과 구분합니다.

근거　[OWASP AI 입력 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## J19 AI가 요청한 조회·수정·전송을 실행하기 전에 서버가 사용자의 권한을 다시 확인하나요?

중요 · AI가 도구나 DB 호출 · 기술 보안 · 확인 주체 에이전트

도구별 허용 작업, 대상 자료와 실행 주체를 대조합니다. 모의 호출에서 권한 밖 작업은 중단되고 중요한 변경은 정해진 승인 절차를 거치는지 확인합니다.

근거　[OWASP AI 입력 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## J20 AI가 생성한 내용이 의도하지 않은 링크·수식·실행 가능한 코드로 처리될 수 있나요?

중요 · AI 답변을 화면·문서·시트에 표시 · 기술 보안 · 확인 주체 에이전트

출력 대상별 허용 형식과 안전한 표시 방식을 검토합니다. 가상 답변의 태그와 등호로 시작하는 문장이 의도대로 표시되는지 확인하고 G21·G22 결과를 재사용합니다.

근거　[OWASP 웹 화면 출력과 XSS 예방](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) / [OWASP AI 입력 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) / [Sheets API ValueInputOption과 RAW](https://developers.google.com/workspace/sheets/api/reference/rest/v4/ValueInputOption)

## J21 앱에서 대화를 지운 뒤에도 외부 AI 서비스나 검색 자료에 사본이 남나요?

사용 전 · 대화 이력 삭제 · 학교 확인 · 확인 주체 학교와 에이전트

앱 DB, 파일·검색 색인, 제공자 로그와 백업을 나누어 삭제 경로와 계약상 보관 기간을 대조합니다. 제공자가 보관하는 부분은 확인 범위와 남는 기간을 설명합니다.

근거　[개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제21조 / 교사개발자 안내서 3부 부록 G 67쪽

## J22 학생 원문이 외부로 나가기 전에 개인정보 제거가 끝나나요?

중요 · 개인정보 가림·요약 후 AI 전송 · 기술 보안 · 확인 주체 에이전트

가상 문장으로 첫 외부 요청 직전의 본문·첨부·메타데이터를 추적합니다. 외부 AI가 원문을 먼저 받으면 그 전송도 C06~C08에서 검토하고 가림 처리를 익명 보장으로 설명하지 않습니다.

근거　[개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제2조·제16조·제28조의8 / 교사개발자 안내서 2부 9장 130쪽

## J23 서버에 키가 없을 때 다른 키를 사용하거나 외부로 요청하지 않나요?

중요 · 비밀 키로 AI를 호출하는 서버 · 기술 보안 · 확인 주체 에이전트

운영·개발·미리보기의 변수 이름과 적용 범위만 대조합니다. 값 누락·빈 값·잘못된 설정을 모의하고 임시 키나 운영 키로 대체하지 않는지 봅니다. 외부 호출 없이 해당 기능만 멈추며 오류에 값이 드러나지 않아야 합니다. 변경 뒤 새 배포에 반영됐는지와 기존 배포의 노출 여부도 구분합니다.

교사에게 설명할 때　키를 설정하지 않았다면 AI 요청을 보내지 않고 “지금은 AI 답변을 받을 수 없어요”라고 알려 줘요. 예비 키를 코드에 적어 두지 않아요.

근거　[Vercel 환경 변수 등록과 변경](https://vercel.com/docs/environment-variables/managing-environment-variables) / [Netlify 환경 변수 등록](https://docs.netlify.com/build/environment-variables/get-started/) / [Netlify 서버 함수의 환경 변수 범위](https://docs.netlify.com/build/functions/environment-variables/) / [OpenAI API 키 보호 권고](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) / [Vercel Secret 선택과 적용 범위](https://vercel.com/docs/environment-variables/sensitive-environment-variables)

## J24 자동 요청이나 여러 창을 이용해도 유료 호출 전에 제한되나요?

중요 · AI·유료 API를 연결할 때 · 기술 보안 · 확인 주체 에이전트

먼저 이용 권한을 확인합니다. 같은 학생의 여러 창·기기·새로고침과 다른 서버 인스턴스에도 한도가 함께 적용되는지 봅니다. 동시에 한도를 확인하고 배정할 때 허용량이 초과되지 않는지, 거부 뒤 외부 호출이 없는지 모의합니다.

교사에게 설명할 때　키가 숨겨져 있어도 자동화 프로그램이 앱에 질문을 반복하면 비용이 생겨요. 학생별 사용량을 서버가 확인한 뒤에만 요청을 보내요.

근거　[OWASP API 자원 사용 제한](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) / [Supabase Edge Functions 사용량 제한](https://supabase.com/docs/guides/functions/examples/rate-limiting)
