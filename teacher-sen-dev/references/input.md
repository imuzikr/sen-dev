# 자유 입력 공통 점검

위기 표현이 가능한 경우 [학생 보호](B.md#student-safety)를 본다.

저장 기술에 관계없이 해당하는 문항만 적용한다. 기존 점검 ID를 유지한다. 로컬 전용이면 서버 기능을 전제하지 않는다. 시트 수식과 잠금은 [G](G.md)를 참고한다.

<a id="g19"></a>

## G19 한 번에 입력할 글자 수와 전체 제출 크기를 수업에 맞게 제한하나요?

중요 · 자유 입력 크기 · 공통 자유 입력 · 기술 보안 · 확인 주체 교사와 에이전트

분량 기준이 이미 있으면 재사용합니다. 서버에서 항목별 길이와 전체 크기를 확인하고 한글·줄바꿈을 포함한 경계값과 초과 입력을 시험합니다. 알리지 않고 글을 자르지 않습니다.

교사 판단 후보　글을 어느 정도 길이까지 쓸 수 있게 할까요?

학생이 쓸 글의 길이를 정해요. 긴 글이 잘리지 않도록 쓰기 전에 길이를 알려 줘요.

선택 예　한 문장 / 한 문단 / 직접 답하기

근거　[OWASP 입력값 검증](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

<a id="g20"></a>

## G20 서버에서도 필수값, 자료형과 허용한 입력 항목을 확인하나요?

중요 · 서버 저장 · 공통 자유 입력 · 기술 보안 · 확인 주체 에이전트

서버나 DB 규칙에서 빈 값, 자료형, 허용 필드와 소유권을 검증합니다. 정상적인 한글과 줄바꿈은 보존하고 권한 밖 변경은 거부합니다. 시트에서는 G07도 확인합니다.

근거　[OWASP 입력값 검증](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

<a id="g22"></a>

## G22 학생이 쓴 HTML 기호나 태그가 교사와 학생 화면에서 글자 그대로 보이나요?

중요 · 사용자 글 표시 · 공통 자유 입력 · 기술 보안 · 확인 주체 에이전트

일반 글은 `textContent` 등으로 표시하고 출력 위치에 맞는 처리를 확인합니다. 가상 글 `<b>연습</b>`이 서식으로 바뀌지 않는지 목록·상세·미리보기에서 시험합니다.

근거　[OWASP 웹 화면 출력과 XSS 예방](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

<a id="g23"></a>

## G23 한 사람의 반복 요청 때문에 다른 학생의 제출이 막히지 않나요?

중요 · 반복 요청 가능 · 공통 자유 입력 · 기술 보안 · 확인 주체 에이전트

서버의 제출자별·활동별 제한과 실행 한도를 봅니다. 같은 학교 공용망에서 로그인·제출·AI 요청을 모의해 한 사람의 반복으로 학급 전체가 막히지 않는지, 정상 이용자에게 재시도 시점과 대안을 알리는지 확인합니다.

근거　[OWASP API 자원 사용 제한](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) / [Apps Script 사용량과 동시 실행 제한](https://developers.google.com/apps-script/guides/services/quotas) Apps Script에 한함

<a id="g24"></a>

## G24 제출하기 전에 학생이 쓰지 말아야 할 개인정보와 글을 읽을 사람을 알 수 있나요?

사용 전 · 학생 자유 입력 · 공통 자유 입력 · 설계 권고 · 확인 주체 에이전트

입력칸 가까이 본인과 친구의 이름, 연락처, 건강 정보 등 수업에 불필요한 내용의 예와 열람 범위를 안내합니다. B03에서 확인한 내용은 다시 묻지 않습니다. 작성자가 실명으로 표시되면 C19를 함께 확인합니다.

근거　교사개발자 안내서 3부 1장 15쪽 / 교사개발자 안내서 2부 9장 130쪽

<a id="g25"></a>

## G25 저장에 실패하거나 결과를 알 수 없을 때 작성한 글을 유지하고 안전하게 다시 시도할 수 있나요?

사용 전 · 저장 실패·재시도 · 공통 자유 입력 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

저장 전 실패와 저장 후 응답 유실을 따로 모의합니다. 작성 내용을 보호하고 같은 요청을 재시도해 한 번만 저장되는지 봅니다. 공용 기기는 B07, 시트는 G17, Firestore는 H09와 연결합니다.

근거　[OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) / [Cloud Firestore 오프라인 동작과 동기화](https://firebase.google.com/docs/firestore/manage-data/enable-offline) Firestore 사용 시 / [Apps Script 서버 함수와 비공개 함수](https://developers.google.com/apps-script/guides/html/communication) 시트 사용 시

<a id="g26"></a>

## G26 저장소에서 반영을 확인한 뒤에만 제출 완료를 표시하나요?

중요 · 저장 상태 표시 · 공통 자유 입력 · 기술 보안 · 확인 주체 에이전트

요청 전송, 저장 중, 저장 확인, 실패, 결과 미확인을 구분합니다. 성공 콜백에서도 서버의 실제 저장 결과를 확인합니다. 시간 초과나 예외 때는 완료 표시와 입력 초기화를 막습니다.

근거　[OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) / [Cloud Firestore 오프라인 동작과 동기화](https://firebase.google.com/docs/firestore/manage-data/enable-offline) Firestore 사용 시 / [Apps Script 서버 함수와 비공개 함수](https://developers.google.com/apps-script/guides/html/communication) 시트 사용 시
