# parse_urgent_messages
로봇 119 버튼, 혹은 "살려줘" 의도에 대한 응급알림 대응 횟수에 대한 정확한 통계 정리
(사용자 정보 페이지의 [통계] 탭에서 출력하는 '응급상황 안내'항목에는 "나 넘어졌어"등 발화에 대한 경고알림 동작 까지도 포함)

1. 데이터 출력
MongoDB의 roai-back: message 콜렉션에서 { title : "긴급 연락", org : "{ORG_NAME}" }으로 검색하고,
[EXPORT COLLECTION] 기능 - Export with filters - Select Fields
- (이 과정에서, 공통 field가 아니라 일부 데이터만 가지고 있는 field는 나타나지 않을 수 있으니, ADD NEW FIELD로 직접 추가해주어야 함)
- Select Output - JSON 선택 - Output경로 선택 - Export

2. 출력된 .json 파일 이름을 본 디렉토리에 위치시킨 후, parse_urgent_messages.py의 input_file 값으로 입력하고 parse_urgent_messages.py 실행
- message_output.csv가 출력됨

3. 엑셀 파일을 하나 생성 후, [데이터] 탭 - 외부 데이터 가져오기: [텍스트] - message_output.csv 선택
- 원본 데이터 형식: "구분 기호로 분리됨", 원본 파일 인코딩: "유니코드(UTF-8)" 선택 - 다음 - 구분 기호: "쉼표" 선택 - 마침
- [데이터] 탭 - 연결: [연결] - 연결 파일 선택하고 제거(연결 유지 시 실행 리소스가 많이 듬)

4. 필요없는 항목은 지우고, 이름 적절히 수정하여 요청한 쪽에 제공
- 제공용 엑셀 파일 예시(예시.응급콜.통계.2025-01-07.xlsx) 참조