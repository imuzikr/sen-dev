# M. 파일 업로드와 다운로드

사진·음성·문서 제출이나 결과물 내려받기가 있을 때만 해당 경로를 살핀다. DB 권한과 파일 저장소 권한을 따로 확인한다.

## M01 수업에 필요한 파일 종류만 받나요?

중요 · 파일 제출 · 기술 보안 · 확인 주체 교사와 에이전트

화면과 서버의 허용 목록을 대조합니다. 수업 목적에 비해 불필요한 형식을 표시하고 교육상 허용할 종류가 불명확할 때만 선택을 요청합니다.

교사 판단 후보　학생이 과제를 제출할 때 어떤 종류의 파일이 꼭 필요한가요?

올릴 수 있는 파일 종류를 정해요. 필요 없는 파일에 개인 정보가 들어올 수 있어요.

선택 예　사진 / 문서 / 직접 답하기

근거　[OWASP 파일 업로드 지침](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) / [OWASP 입력값 검증](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

## M02 서버가 파일 이름이나 확장자 외에 실제 파일 형식도 확인하나요?

중요 · 첨부파일 형식 검사 · 기술 보안 · 확인 주체 에이전트

명시된 형식, 파일의 식별 정보와 실제 읽기 결과를 함께 검토합니다. 서로 맞지 않는 무해한 시험 파일은 저장이나 공개 전에 거부하는지 확인합니다.

근거　[OWASP 파일 업로드 지침](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

## M03 한 파일 크기와 학생별 누적 용량을 제한하나요?

중요 · 학생별 파일 보관 · 설계 권고 · 확인 주체 교사와 에이전트

서버의 개별 크기·개수·누적 용량 정책과 저장소 한도를 대조합니다. 가상 자료로 한도 경계와 초과 시 안내를 확인하고 운영 저장소에 부하를 주지 않습니다.

교사 판단 후보　과제 하나에 파일을 몇 개까지 올려야 하나요?

한 번에 올릴 수 있는 파일 개수를 정해요. 학생이 보내기 전에 개수를 알 수 있게 해요.

선택 예　한 개 / 여러 개 / 미정

근거　[OWASP 파일 업로드 지침](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) / [OWASP API 자원 사용 제한](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

## M04 학생 이름이나 학번이 원본 파일명에서 저장 경로나 공개 링크로 옮겨가나요?

중요 · 파일명 저장·공개 · 기술 보안 · 확인 주체 에이전트

B04와 함께 저장 이름 생성 방식, 내려받기 이름, 미리보기와 기록을 추적합니다. 개인 식별 정보가 없는 내부 식별자와 원본 이름 보관 필요성을 구분합니다.

근거　[OWASP 파일 업로드 지침](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) / 교사개발자 안내서 3부 1장 12쪽

## M05 촬영 위치나 기기 정보 등 불필요한 사진 속성이 공유본에도 남나요?

중요 · 사진 업로드·재공유 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 위치 태그를 넣은 시험 사진의 원본, 처리본과 미리보기를 비교합니다. 제거한 시점과 원본이 보관·전송되는 범위를 별도로 기록합니다.

근거　[OWASP 파일 업로드 지침](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제16조

## M06 파일 주소가 알려져도 허용된 사람과 기간에만 자료를 열 수 있나요?

중요 · 비공개 첨부와 공유 주소 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 계정 두 개와 비로그인 상태에서 원본·미리보기·만료 후 접근을 확인합니다. Firebase Storage 규칙, Supabase 버킷 정책, Drive 권한 중 해당 설정을 보고 주소만 알면 볼 수 있는 기간을 명시합니다.

근거　[Cloud Storage for Firebase 보안 규칙](https://firebase.google.com/docs/storage/security) / [Supabase 버킷과 파일 접근 정책](https://supabase.com/docs/guides/storage/buckets/fundamentals) / [Google Drive 공유 권한](https://support.google.com/drive/answer/2494822?hl=ko) / [개인정보의 안전성 확보조치 기준 · 개인정보보호위원회고시 제2026-9호](https://www.law.go.kr/LSW/admRulLsInfoP.do?admRulSeq=2100000281400) 제6조 제3항

## M07 업로드한 파일이 서버나 브라우저에서 의도치 않게 실행되지 않도록 분리했나요?

중요 · 업로드 저장·미리보기 · 기술 보안 · 확인 주체 에이전트

저장 위치의 실행 권한, 별도 제공 경로와 응답 형식을 검토합니다. 허용하지 않는 형식이 미리보기나 직접 열기에서 실행될 수 있으면 공개를 보류합니다.

근거　[OWASP 파일 업로드 지침](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) / [OWASP 웹 화면 출력과 XSS 예방](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

## M08 제출물을 지우면 원본·썸네일·변환본과 기존 공유 링크도 함께 처리되나요?

사용 전 · 첨부가 있는 제출물 삭제 · 기술 보안 · 확인 주체 에이전트 · 실행 시험

가상 제출물 삭제 전후에 메타데이터, 파일 저장소와 공유 상태를 대조합니다. 보존 예외나 지연 삭제가 있다면 근거와 완료 예정 시점을 남깁니다.

근거　[개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제21조 / 교사개발자 안내서 3부 부록 G 67쪽
