# LG-Centrex-API
LG 고급형 센트릭스 API 연동 파이썬 라이브러리

## 사용방법
```python
from lgcentrex import PhoneClient, build_credentials

cred = build_credentials("07012345678", "my-password")
client = PhoneClient(cred)

try:
    res = client.dial("01012345678")
    print("Dial OK:", res)
except Exception as e:
    print("Error:", e)
```

## TODO
-[ ] PyPI 업로드
-[ ] 문서화
-[ ] 테스트코드 추가

## 구현/미구현 API
### 1.전화 관련 API

-[x] 전화 걸기 (`clickdial`)
-[x] 전화 끊기 (`hangup`)
-[x] 녹취 시작 (`startrecord`)
-[x] 녹취 종료 (`stoprecord`)
-[ ] 보류 시작 (`starthold`)
-[ ] 보류 종료 (`stophold`)
-[ ] 회의통화 (`conference`)

### 2. 조회 관련 API

-[ ] 주소록 조회 (`addresslist`)
-[ ] 녹취 목록 조회 (`recordlist`)
-[ ] 통화이력 조회 (`callhistory`)
-[ ] 사용자 정보 조회 (`userinfo`)

### 3. 문자 메시지 관련 API

-[ ] 문자메시지 전송 (`smssend`)
-[ ] 문자 수신시 URL알림 설정 (`setsmscallback`)
-[ ] 문자 수신시 URL알림 설정 정보 조회 (`getsmscallback`)
-[ ] 문자 수신시 URL알림 설정 정보 삭제 (`delsmscallback`)
-[ ] 문자 수신 목록 조회 (`smslist`)

### 4. 착신전환 관련 API

-[ ] 착신전환 설정 (`setforward`)
-[ ] 착신전환 해제 (`stopforward`)
-[ ] 착신전환 유형별 설정 (`setforwardtype`)
-[ ] 착신전환 유형별 설정 정보 조회 (`getforwardtype`)

### 5. 전화 수신 URL 알림 관련 API

-[ ] 전화 수신시 URL알림 설정 (`setringcallback`)
-[ ] 전화 수신시 URL알림 설정 정보 조회 (`getringcallback`)
-[ ] 전화 수신시 URL알림 설정 정보 삭제 (`delringcallback`)

### 상태 조회 관련 API
-[ ] 단말 상태 조회 (`phonestatus`)
-[ ] 채널 정보 조회 (`channelstatus`)

### 7. 기타 API
-[ ] 외부인입번호별 수신 통화이력 조회 (`inboundcallhistory`)
-[ ] 녹취 파일 다운로드 (`recordfiledownload`)
-[ ] 녹취 파일 삭제 (`recordfiledelete`)
