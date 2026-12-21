# O. 학생 간 상호작용과 게시물 보호

학생끼리 게시글·댓글·채팅·질문·답변을 공유할 때 해당 기능만 고른다. 교사만 읽는 소감함에는 일괄 적용하지 않는다. 운영 권고이며 우선순위는 위험에 따른 개발 기준이다. 실제 접근 통제는 F와 해당 저장소에서 검증한다.

## O01 글 유형별로 허용된 사람만 읽나요?

중요 · 학생 간 공유 · 설계 권고 · 확인 주체 에이전트

F01·F05로 질문·답변·댓글·미리보기의 공개 대상을 확인합니다. 가상 같은 반·타 반·비로그인 사용자의 허용과 거부를 대조합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## O02 다른 학생을 사칭하여 작성할 수 없나요?

중요 · 글·답변 작성 · 설계 권고 · 확인 주체 에이전트

서버가 검증한 계정에 작성자를 연결하는지 확인합니다. 동명이인과 클라이언트가 보낸 작성자 변경을 구분해 시험합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## O03 부적절한 게시물이나 개인정보 노출을 안전하게 알릴 수 있나요?

권장 · 공유 글 · 설계 권고 · 확인 주체 에이전트

C20과 묶어 앱 내 신고 또는 학교의 대체 경로를 찾습니다. 가상 신고가 담당자에게만 전달되고 불필요한 원문 복사 없이 접수되는지 확인합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP 기록 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## O04 신고 사실이나 신원이 다른 학생에게 드러나지 않나요?

중요 · 신고 접수 · 설계 권고 · 확인 주체 에이전트

C21을 재사용합니다. 게시자와 다른 학생에게 신고자·사유·신고 내역이 응답, 알림, 활동 기록 등으로 전달되지 않는지 확인합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP 기록 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## O05 담당 교사가 문제가 되는 글을 신속하게 비공개로 전환할 수 있나요?

사용 전 · 교사 검토 · 설계 권고 · 확인 주체 에이전트

가상 신고부터 숨김과 복원까지 시험합니다. 담당 범위 밖 교사와 학생의 관리 요청을 거부하고 처리 내역을 보호하는지 확인합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP 기록 보호 지침](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## O06 기존 링크와 열린 화면에서도 숨긴 내용이 가려지나요?

중요 · 가림·공개 취소 · 설계 권고 · 확인 주체 에이전트

F07 및 해당 시 H15와 함께 이전 링크·열린 탭·검색·캐시·재접속을 시험합니다. 작성 중인 다른 글이 유지되는지도 봅니다. 이미 받은 사본의 회수를 보장하지 않습니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP REST 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)

## O07 작성자가 글을 변경할 수 있는 기간과 범위가 정해졌나요?

사용 전 · 수정·삭제 · 설계 권고 · 확인 주체 교사와 에이전트

답변이 달린 원글을 포함해 기한 전후의 허용 동작을 가상 자료로 시험합니다. 권리 행사 절차는 별개로 C10과 연결합니다.

교사 판단 후보　답변이 달린 뒤에도 질문을 고칠 수 있게 할까요?

답변이 달린 질문을 고칠 수 있는지 정해요. 질문을 바꾸면 이미 달린 답변과 내용이 맞지 않을 수 있어요.

선택 예　수정 허용 / 수정 기한 정하기 / 미정

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제36조

## O08 삭제 요청과 조사 자료 보존이 겹치면 누가 어떻게 처리하나요?

사용 전 · 삭제 요구와 조사 필요가 겹침 · 설계 권고 · 확인 주체 학교와 에이전트

학교 담당자가 공개 차단, 별도 보존의 근거·범위·열람 권한·종료일과 파기 절차를 결정하도록 합니다. 신고만으로 전부 무기한 보존하지 않습니다.

근거　[개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제21조·제36조·제37조

## O09 알림에 학생의 이름이나 민감한 원문이 불필요하게 노출되나요?

사용 전 · 알림·미리보기 · 설계 권고 · 확인 주체 에이전트

잠금 화면·메일 제목·앱 알림과 링크 미리보기를 가상 자료로 확인합니다. 내용은 인증 후 다시 권한을 확인한 뒤 보여 주도록 권합니다.

근거　[개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제16조 / [OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## O10 이전 학급 권한이 종료되면 기존 접속에서도 접근이 차단되나요?

중요 · 졸업·전학·학급 변경 · 설계 권고 · 확인 주체 에이전트

E14·E20과 함께 가상 학생의 소속 종료 전후에 구독, 기존 세션, 직접 링크와 새 알림을 대조합니다. 새 학급의 정상 기능도 확인합니다.

근거　[OWASP 요청별 권한 확인](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) / [OWASP 세션 관리 지침](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
