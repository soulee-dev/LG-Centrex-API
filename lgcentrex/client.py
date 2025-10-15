from typing import Any, Dict, Optional
from pydantic import TypeAdapter
from .models import ApiResponse, Credentials, ServiceCode, ActionResult
from .exceptions import to_domain_exception
from .transport import HttpTransport, AsyncHttpTransport

DEFAULT_BASE = "https://centrex.uplus.co.kr/RestApi"

def _build_url(base: str, method: str) -> str:
    return f"{base.rstrip('/')}/{method}"

class PhoneClient:
    def __init__(self, credentials: Credentials, base_url: str = DEFAULT_BASE, transport: Optional[HttpTransport] = None):
        self._cred = credentials
        self._base = base_url
        self._t = transport or HttpTransport()

    def _call(self, method: str, payload: Dict[str, Any]) -> ApiResponse:
        url = _build_url(self._base, method)
        params = {"id": self._cred.phone_id, "pass": self._cred.pass_sha512, **payload}

        raw = self._t.post_json(url, params)
        print(raw)
        resp = TypeAdapter(ApiResponse).validate_python(raw)

        if resp.SVC_RT != ServiceCode.OK:
            raise to_domain_exception(resp.SVC_RT, resp.SVC_MSG, method=method, detail=resp.datas_dict())
        return resp

    def clickdial(self, destnumber: str) -> ActionResult:
        """
        전화걸기: https://centrex.uplus.co.kr/RestApi/clickdial
        Request: { id, pass, destnumber }
        Response DATAS: { STATUS, (optional) CHANNEL? }
        주의: 자신의 단말이 먼저 링 → 수신해야 결과 응답.
        """
        if not destnumber or not any(ch.isdigit() for ch in destnumber):
            raise ValueError("destnumber is required and must contain digits.")
        resp = self._call("clickdial", {"destnumber": destnumber})
        return TypeAdapter(ActionResult).validate_python(resp.DATAS or {})

    def hangup(self) -> ActionResult:
        """
        전화끊기: https://centrex.uplus.co.kr/RestApi/hangup
        통화 중일 때만 동작. DATAS: { STATUS, CHANNEL }
        """
        resp = self._call("hangup", {})
        return TypeAdapter(ActionResult).validate_python(resp.DATAS or {})

    def startrecord(self) -> ActionResult:
        """
        녹취 시작: https://centrex.uplus.co.kr/RestApi/startrecord
        (녹취 가능 개수 초과 시 진행 안 될 수 있음)
        DATAS: { STATUS, CHANNEL }
        """
        resp = self._call("startrecord", {})
        return TypeAdapter(ActionResult).validate_python(resp.DATAS or {})

    def stoprecord(self) -> ActionResult:
        """
        녹취 종료: https://centrex.uplus.co.kr/RestApi/stoprecord
        DATAS: { STATUS, CHANNEL }
        """
        resp = self._call("stoprecord", {})
        return TypeAdapter(ActionResult).validate_python(resp.DATAS or {})
