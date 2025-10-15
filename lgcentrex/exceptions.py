from __future__ import annotations
from typing import Dict, Type, Optional
from .models import ServiceCode

class TransportError(Exception):
    """네트워크/직렬화 등 전송 단계에서의 에러."""
    pass

class TimeoutError(TransportError):
    pass

# --- Base domain error ---
class UPlusApiError(Exception):
    """
    SVC_RT != '0000' 일 때 발생하는 도메인 예외의 베이스.
    """
    def __init__(self, code: str, message: str, *, method: Optional[str] = None, detail: Optional[dict] = None):
        super().__init__(f"[{code}] {message}")
        self.code = code
        self.message = message
        self.method = method
        self.detail = detail or {}

    # 범주화 헬퍼(관측 로그/알림 라우팅 등에 유용)
    @property
    def is_auth_error(self) -> bool:
        return self.code in {ServiceCode.AUTH_ERR_USER, ServiceCode.AUTH_ERR_PASS}

    @property
    def is_client_input_error(self) -> bool:
        return self.code in {
            ServiceCode.PARAM_ERR_REQ, ServiceCode.PARAM_ERR_INV,
            ServiceCode.OVER_MSGLENGTH, ServiceCode.OVER_DSTNUMBERS,
            ServiceCode.UNKNOWN_COMMAND, ServiceCode.ERR_COMMAND,
        }

    @property
    def is_server_error(self) -> bool:
        return self.code in {ServiceCode.ERR_PROCESS, ServiceCode.ETC_ERR}

# --- Fine-grained domain errors ---
class ParameterMissingError(UPlusApiError): ...
class ParameterInvalidError(UPlusApiError): ...
class AuthUserError(UPlusApiError): ...
class AuthPasswordError(UPlusApiError): ...
class UnknownCommandError(UPlusApiError): ...
class HostInfoError(UPlusApiError): ...
class NoPermissionError(UPlusApiError): ...
class ProcessError(UPlusApiError): ...
class OverMsgLengthError(UPlusApiError): ...
class OverDstNumbersError(UPlusApiError): ...
class NoSmsCountError(UPlusApiError): ...
class ApiNameError(UPlusApiError): ...
class NoDataError(UPlusApiError): ...
class UnknownPhoneStatusError(UPlusApiError): ...
class NoChannelError(UPlusApiError): ...
class EtcError(UPlusApiError): ...

# 가독성 한글 메시지 힌트
KOR_HINTS: Dict[str, str] = {
    ServiceCode.PARAM_ERR_REQ:   "필수 입력값이 누락되었습니다.",
    ServiceCode.PARAM_ERR_INV:   "요청 파라미터 형식/값이 올바르지 않습니다.",
    ServiceCode.AUTH_ERR_USER:   "회원정보 인증에 실패했습니다.",
    ServiceCode.AUTH_ERR_PASS:   "비밀번호가 올바르지 않습니다.",
    ServiceCode.ERR_COMMAND:     "지원하지 않는 명령입니다.",
    ServiceCode.NO_HOST:         "Host 정보가 올바르지 않습니다.",
    ServiceCode.NO_PERM:         "권한이 없습니다.",
    ServiceCode.ERR_PROCESS:     "내부 프로세스 오류가 발생했습니다.",
    ServiceCode.OVER_MSGLENGTH:  "메시지 길이를 초과했습니다.",
    ServiceCode.OVER_DSTNUMBERS: "동시 발송 개수를 초과했습니다.",
    ServiceCode.NO_SMSCOUNT:     "남은 SMS 발송 건수가 없습니다.",
    ServiceCode.UNKNOWN_COMMAND: "API 명령(메서드) 이름 오류입니다.",
    ServiceCode.NO_DATA:         "조회된 정보가 없습니다.",
    ServiceCode.NO_STATUS:       "알 수 없는 폰 상태입니다.",
    ServiceCode.NO_CHANNEL:      "통화 중 채널이 없습니다.",
    ServiceCode.ETC_ERR:         "기타 오류입니다.",
}

# 코드 → 예외 클래스 매핑
_CODE_TO_EXC: Dict[str, Type[UPlusApiError]] = {
    ServiceCode.PARAM_ERR_REQ:   ParameterMissingError,
    ServiceCode.PARAM_ERR_INV:   ParameterInvalidError,
    ServiceCode.AUTH_ERR_USER:   AuthUserError,
    ServiceCode.AUTH_ERR_PASS:   AuthPasswordError,
    ServiceCode.ERR_COMMAND:     UnknownCommandError,
    ServiceCode.NO_HOST:         HostInfoError,
    ServiceCode.NO_PERM:         NoPermissionError,
    ServiceCode.ERR_PROCESS:     ProcessError,
    ServiceCode.OVER_MSGLENGTH:  OverMsgLengthError,
    ServiceCode.OVER_DSTNUMBERS: OverDstNumbersError,
    ServiceCode.NO_SMSCOUNT:     NoSmsCountError,
    ServiceCode.UNKNOWN_COMMAND: ApiNameError,
    ServiceCode.NO_DATA:         NoDataError,
    ServiceCode.NO_STATUS:       UnknownPhoneStatusError,
    ServiceCode.NO_CHANNEL:      NoChannelError,
    ServiceCode.ETC_ERR:         EtcError,
}

def to_domain_exception(code: str, msg: str, *, method: str | None = None, detail: dict | None = None) -> UPlusApiError:
    # 메시지에 한국어 힌트 덧붙이기(운영 로그/UX 개선용)
    kor = KOR_HINTS.get(code)
    if kor and msg and msg != "OK":
        msg = f"{msg} / {kor}"
    exc_cls = _CODE_TO_EXC.get(code, UPlusApiError)
    return exc_cls(code, msg, method=method, detail=detail or {})
