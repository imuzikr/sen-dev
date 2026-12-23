# N. 데이터 전송과 저장 보안

실제로 쓰는 통신 구간과 저장 위치만 선택한다. 암호화·백업·운영 설정의 확인 범위를 개발 환경과 구분한다.

### 다른 주소로 요청하거나 CORS 오류가 날 때만 보충하기

학교 웹앱이 같은 주소의 /api/feedback을 호출한다면 경로만 달라서 CORS 설정을 추가할 필요가 없다. 웹앱과 API의 출처가 다르거나 교사가 물으면 N06의 쉬운 설명을 사용한다. 서버에서 AI 서비스로 보내는 요청에는 브라우저 CORS가 적용되지 않는다.

오류가 나면 실제 요청 주소와 응답 상태부터 살펴본다. 주소 오류, 로그인 실패, 서버 오류도 구분한다. 해결을 위해 모든 사이트(*)를 일괄 허용하지 않는다. 공개 자료와 학급 전용 자료를 구분한다. 브라우저가 응답을 읽지 못해도 제출·과금이 이미 발생할 수 있으므로 재시도 전에 처리 여부를 확인한다. 인증, 요청 권한, 중복 처리 방지는 각각 시험한다.

## N01 실사용 환경의 모든 구간에서 HTTPS 등 보호된 통신을 사용하나요?

중요 · 웹앱·서버·외부 API 통신 · 기술 보안 · 확인 주체 에이전트

브라우저, 서버 간 API, 첨부 전송과 외부 서비스의 실제 연결 설정을 대조합니다. 로컬 개발 환경과 운영 환경을 분리하고 인증서 확인을 생략한 구간을 표시합니다.

근거　[OWASP 통신 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제7조 제1항·제4항

## N02 URL에 학생 이름, 학번, 답안 또는 인증 토큰이 포함되나요?

중요 · 주소·초대·공유·이동 경로 · 기술 보안 · 확인 주체 에이전트

가상 값으로 경로·쿼리·주소 조각과 리디렉션을 확인합니다. 불가피한 한시적 접근 링크는 수명·권한과 기록 노출을 확인하고 실제 URL은 보고하지 않습니다.

근거　[OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) / [OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## N03 자료 종류와 처리 환경에 필요한 암호화가 적용되어 있나요?

중요 · 개인정보 전송·저장 · 학교 확인 · 확인 주체 학교와 에이전트

인증정보와 고유식별정보 등 자료 유형별로 전송, DB, 파일, 단말 보관을 구분합니다. 적용 기준과 공급자 설정 증빙을 대조하고 기본값만으로 운영 상태를 확정하지 않습니다.

근거　[개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제7조 / [OWASP 암호화 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)

## N04 암호화 키와 암호문에 접근할 수 있는 권한이 적절히 분리되어 있나요?

중요 · 암호화 키 관리 · 기술 보안 · 확인 주체 에이전트

키 관리 위치, 서비스 계정 권한, 교체·복구 절차와 백업 경로를 확인합니다. 공급자 관리 영역은 계약·설정 증빙으로 구분하고 원본 키는 요청하지 않습니다.

근거　[OWASP 암호화 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) / [OWASP 비밀 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## N05 오류가 발생할 때 화면이나 응답에 내부 정보와 비밀값이 드러나나요?

중요 · 오류 안내·API 응답 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 입력 오류와 모의 서비스 실패 시 학생 화면과 응답 본문을 비교합니다. 내부 경로, DB 구조, 원문, 키가 보이면 값을 가린 위치와 유형만 기록합니다.

근거　[OWASP 오류 처리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) / [OWASP 기록 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## N06 허용한 웹사이트 범위와 서버의 사용자별 권한 검사를 각각 확인했나요?

중요 · 브라우저에서 API 호출 · 기술 보안 · 확인 주체 에이전트

통신 방식·호스트·포트와 환경별 허용 목록을 대조합니다. 출처를 그대로 반사하지 않습니다. 쿠키를 포함한 요청에는 허용 출처 *를 쓸 수 없습니다. 필요하면 사전 요청(OPTIONS)과 실제 응답을 구분합니다. 요청별 인증·권한(F02)과 AI 사용량(J07)도 검사합니다.

교사에게 설명할 때　CORS는 다른 주소의 웹앱에서 브라우저가 서버 응답을 읽어도 되는지 정하는 규칙이에요. 이 규칙만으로는 서버에 직접 요청하는 사람을 막을 수 없어요.

근거　[OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [MDN 브라우저의 교차 출처 리소스 공유(CORS)](https://developer.mozilla.org/ko/docs/Web/HTTP/Guides/CORS)

## N07 개인정보가 브라우저나 중간 캐시에 남아 다른 사용자에게 보일 수 있나요?

중요 · 개인정보 화면·응답·오프라인 기능 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

응답의 캐시 정책과 CDN·서비스 워커 저장 범위를 확인합니다. 가상 계정 교체 후 이전 응답 재사용 여부를 B07·E12와 함께 시험합니다.

근거　[OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) / [OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## N08 백업과 내보낸 자료도 필요한 접근 제한과 보호조치를 적용받나요?

중요 · 백업·스냅샷·내보낸 사본 · 학교 확인 · 확인 주체 학교와 에이전트

원본과 사본의 공유 대상, 암호화, 보관 기간과 복구 권한을 비교합니다. 교사 기기·USB에 둔 사본은 암호화합니다. 사본을 내려받지 않고 설정만 확인하며 복구 시험은 L12~L13에 연결합니다.

근거　[OWASP 암호화 저장 지침](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제29조 / 교사개발자 안내서 2부 7장 99쪽 / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제7조 제5항
