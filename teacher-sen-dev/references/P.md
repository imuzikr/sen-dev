# P. Microsoft 365 Education과 Teams

앱에서 실제 사용하는 기능만 고른다. Teams에 일반 링크만 안내하면 P 문항을 일괄 적용하지 않는다. 아래 번호는 이 문항집의 ID다. 안내서 원문 코드와 구분한다. 학교와 함께 확인할 때도 에이전트가 먼저 살피고, 볼 수 없는 설정만 담당자에게 요청한다.

[학교 서비스와 제품별 확인](platforms.md)에서 실제 사용하는 기능만 고른다.

## P01 허용한 학교 구성원만 자기 역할로 들어올 수 있나요?

중요 · Microsoft 로그인 · 기술 보안 · 확인 주체 에이전트

Microsoft Entra ID에서 앱이 허용한 계정 유형과 조직을 서버 검증 코드와 대조합니다. 이메일 끝부분만 믿지 않습니다. F01·F05와 함께 가상 개인 계정, 다른 학교, 초대 손님, 같은 학교 다른 반, 담당 교사의 접근 결과를 비교합니다. 학교 계정만으로 교사 권한을 주지 않습니다.

근거　[Microsoft · 로그인할 계정 유형과 조직 확인](https://learn.microsoft.com/en-us/entra/identity-platform/supported-accounts-validation)

## P02 학교가 이번 제품과 사용 목적을 허용했나요?

사용 전 · 학교 서비스 이용 범위 · 학교 확인 · 확인 주체 학교와 에이전트

학교가 승인한 서비스 목록과 계약, 사용권, 학생용 설정을 실제 기능과 대조합니다. Teams 사용만으로 Forms, Power Apps, 외부 연결, AI까지 허용됐다고 보지 않습니다. 계정 인증과 답안 보관을 나눠 C의 관련 문항에서 기존 안내를 확인합니다. D08~D12에서 학교가 선정한 도구에 이번 앱과 사용 방식도 포함되는지 확인합니다.

근거　[Microsoft · 교육용 서비스별 제공 범위](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-education)

## P03 자료별 보관 장소와 해외에서 처리하거나 조회할 가능성을 확인했나요?

중요 · 학생 정보 처리 위치 · 학교 확인 · 확인 주체 학교와 에이전트

허용된 자료를 먼저 봅니다. 부족하면 관리자에게 Microsoft 365 관리 센터의 설정 → 조직 설정 → 조직 프로필 → 데이터 위치에서 해당 서비스별 표시 내용을 확인해 달라고 합니다. 이 화면은 표시된 자료의 보관 위치만 보여 줍니다. 백업·지원 인력의 조회·재위탁·연결 서비스는 계약 등으로 따로 확인합니다. C08의 근거가 불분명하면 실제 학생 정보 전송을 보류합니다.

근거　[Microsoft · 관리 센터에서 데이터 위치 확인](https://learn.microsoft.com/en-us/microsoft-365/data-residency/m365-dr-data-location-card?view=o365-worldwide) / [개인정보 보호법 · 국가법령정보센터](https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260911&lsiSeq=283839) 제28조의8

## P04 학생이 보낸 원본과 복사본은 각각 어디에 남나요?

중요 · 파일·설문 결과 저장 · 기술 보안 · 확인 주체 에이전트

Teams 채널에 올린 파일은 해당 SharePoint 사이트, 채팅에 직접 올린 파일은 보낸 사람의 OneDrive에서 확인합니다. 기존 링크는 원래 위치를 따라갑니다. Forms 응답과 Excel 파일, Lists 항목과 내려받은 사본도 구분합니다. 가상 제출 한 건으로 저장 위치·소유자·조회자·보관 기한을 확인합니다.

근거　[Microsoft · Teams 파일 저장 위치](https://support.microsoft.com/ko-kr/teams/files/file-storage-in-microsoft-teams) / [Microsoft · Forms와 Excel 통합 문서](https://support.microsoft.com/en-us/forms/microsoft-forms-and-excel-workbooks)

## P05 자료를 볼 필요가 없는 사람도 링크로 볼 수 있나요?

중요 · 링크·폴더·사이트 공유 · 기술 보안 · 확인 주체 에이전트

원본의 액세스 관리에서 직접 부여한 권한, 상위 폴더와 그룹, 손님, 누구나 또는 조직 전체에 허용한 링크를 확인합니다. 관리자 설정만으로 통과시키지 않습니다. 승인된 시험 공간에서 가상 학생·다른 반·외부인·로그아웃 상태로 새 링크와 이전 링크의 읽기와 수정을 각각 시험합니다.

근거　[Microsoft · SharePoint와 OneDrive의 외부 공유](https://learn.microsoft.com/en-us/sharepoint/turn-external-sharing-on-or-off)

## P06 학생은 자기 답안과 점수, 선생님 의견만 볼 수 있나요?

중요 · 개인별 제출·성적 · 기술 보안 · 확인 주체 에이전트

Teams 과제는 학급 SharePoint에서 학생 제출 파일(Student Work)과 수업 공용 파일(Class Files)을 구분합니다. 점수와 교사 의견의 저장·조회 경로도 따로 봅니다. F05와 함께 가상 학생 두 명으로 목록, 파일 주소, 앱 응답과 돌려준 과제를 대조합니다. 다른 학생의 비공개 자료는 볼 수 없어야 하고 담당 교사는 필요한 자료를 볼 수 있어야 합니다.

근거　[Microsoft · Teams 과제와 성적의 저장 방식](https://learn.microsoft.com/en-us/microsoftteams/expand-teams-across-your-org/assignments-in-teams)

## P07 앱이 필요한 자료만 읽고 바꿀 수 있나요?

중요 · Entra 앱 등록·Graph 연동 · 기술 보안 · 확인 주체 에이전트

앱 등록의 요청 권한과 실제로 허용한 권한을 대조합니다. 로그인한 사용자를 대신하는 권한과 앱 혼자 사용하는 권한을 나눕니다. 학급 한 곳만 필요한데 학교 전체의 파일이나 명단을 읽는지 확인합니다. 관리자의 앱 권한 승인을 개인정보 처리 동의로 기록하지 않습니다.

근거　[Microsoft · Microsoft Graph 권한 유형](https://learn.microsoft.com/en-us/graph/permissions-overview) / [Microsoft · 로그인할 계정 유형과 조직 확인](https://learn.microsoft.com/en-us/entra/identity-platform/supported-accounts-validation)

## P08 자동으로 보낼 때 누구의 권한으로 어떤 정보가 어디까지 가나요?

중요 · Power Automate 자동 처리 · 기술 보안 · 확인 주체 에이전트

시작 조건부터 각 연결 계정, 실행자·공동 소유자, 받는 곳, 실행 기록과 재시도까지 추적합니다. 학교의 연결 제한 정책도 대조합니다. 외부 앱·메일·AI 전송은 C06~C09와 J의 해당 항목을 확인합니다. 실제 발송 없이 가상 자료로 다른 학생의 정보까지 전달되는지 시험합니다.

근거　[Microsoft · Power Automate 공동 소유자와 실행 권한](https://learn.microsoft.com/en-us/power-automate/create-team-flows) / [Microsoft · Power Platform 연결 및 데이터 정책](https://learn.microsoft.com/en-us/power-platform/guidance/adoption/dlp-strategy)

## P09 앱 밖에서 원본을 확인해도 다른 학생의 자료가 보호되나요?

중요 · Power Apps 연동 · 기술 보안 · 확인 주체 에이전트

앱 실행·편집 권한과 Excel, SharePoint 목록, Dataverse 등 원본의 권한을 따로 봅니다. 화면 필터만 믿지 않습니다. 가상 계정 두 개로 앱과 원본에서 다른 학생의 행을 읽거나 바꿀 수 없는지 확인합니다. 공유 연결이 누구의 권한으로 동작하는지도 확인합니다.

근거　[Microsoft · Power Apps 공유](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/share-app) / [Microsoft · Power Apps 연결 자료의 권한](https://learn.microsoft.com/en-us/powerapps/maker/canvas-apps/share-app-resources)

## P10 담당 교사가 바뀌거나 계정이 사라져도 필요한 자료를 관리할 수 있나요?

사용 전 · 담당자 변경·종료 · 학교 확인 · 확인 주체 학교와 에이전트

학교가 정한 보존·삭제 기준에 따라 OneDrive 원본, Forms, 앱과 자동 작업의 소유자와 연결 계정을 적습니다. 이전 가능한지 확인하고 필요하면 새 연결로 다시 구성할 계획을 세웁니다. L05~L08과 함께 비밀번호 공유 없이 새 담당자의 접근·중지와 이전 권한 회수를 가상 환경에서 확인합니다.

근거　[Microsoft · 클라우드 흐름 소유자 변경](https://learn.microsoft.com/en-us/power-automate/change-cloud-flow-owner) / [Microsoft · Power Automate 공동 소유자와 실행 권한](https://learn.microsoft.com/en-us/power-automate/create-team-flows) / [Microsoft · Teams 파일 저장 위치](https://support.microsoft.com/ko-kr/teams/files/file-storage-in-microsoft-teams)
