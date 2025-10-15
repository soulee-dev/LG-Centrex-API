from typing import Any, Dict, Optional
from enum import Enum
from pydantic import BaseModel, Field

class ServiceCode(str, Enum):
    OK              = "0000"  # 정상처리
    PARAM_ERR_REQ   = "1001"  # 필수 Parameter 누락
    PARAM_ERR_INV   = "1002"  # Parameter 정보 오류
    AUTH_ERR_USER   = "1003"  # 회원정보 인증 오류
    AUTH_ERR_PASS   = "1004"  # 비밀번호 오류
    ERR_COMMAND     = "1005"  # 알 수 없는 명령
    NO_HOST         = "2001"  # Host 정보 오류
    NO_PERM         = "2002"  # 권한 없음
    ERR_PROCESS     = "3001"  # 내부 프로세스 오류
    OVER_MSGLENGTH  = "3002"  # 메시지 길이 초과
    OVER_DSTNUMBERS = "3003"  # 동시 발송 개수 초과
    NO_SMSCOUNT     = "3004"  # 남은 SMS 발송건수 없음
    UNKNOWN_COMMAND = "4001"  # API 명 오류
    NO_DATA         = "4002"  # 정보 없음
    NO_STATUS       = "4003"  # 알 수 없는 폰 상태
    NO_CHANNEL      = "4004"  # 통화 중 채널 없음
    ETC_ERR         = "9999"  # 기타 오류

class ApiResponse(BaseModel):
    SVC_RT: str = Field(..., description="Service return code, '0000' on success")
    SVC_MSG: str = Field(..., description="Service message")
    #  TODO: more specific type if possible
    DATAS: Any = Field(default=None)

    def is_ok(self) -> bool:
        return self.SVC_RT == ServiceCode.OK

class ActionResult(BaseModel):
    STATUS: str = Field(..., description="명령수행 결과 메시지")
    CHANNEL: Optional[str] = Field(None, description="현재 통화중 채널정보(있을 때만)")

class Credentials(BaseModel):
    phone_id: str
    pass_sha512: str