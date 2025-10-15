import json
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import httpx
from .exceptions import TransportError, TimeoutError

class HttpTransport:
    def __init__(
        self,
        timeout: float = 5.0,
        retries: int = 3,
        backoff_factor: float = 0.5,
        client: Optional[httpx.Client] = None,
    ):
        self._timeout = timeout
        self._retries = retries
        self._backoff = backoff_factor
        self._client = client or httpx.Client(timeout=self._timeout)

    def post_json(self, base_url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        POST로 요청하지만, payload는 JSON body가 아닌 URL query string으로 붙여 전송.
        Centrex API 특성에 맞춘 전용 메서드.
        """
        last_exc = None
        query = urlencode(params, doseq=True)
        url = f"{base_url}?{query}"

        for attempt in range(self._retries):
            try:
                r = self._client.post(url, headers={"Content-Type": "application/json"})
                r.raise_for_status()

                # 혹시 JSON이 아닌 응답일 때도 안전하게 처리
                ctype = r.headers.get("content-type", "")
                if "application/json" not in ctype:
                    text = r.text.strip()
                    return {"SVC_RT": "9999", "SVC_MSG": "NON_JSON_RESPONSE", "DATAS": text}

                return r.json()
            except httpx.TimeoutException as e:
                last_exc = e
                if attempt == self._retries - 1:
                    raise TimeoutError(str(e)) from e
            except (httpx.RequestError, json.JSONDecodeError) as e:
                last_exc = e
                if attempt == self._retries - 1:
                    raise TransportError(str(e)) from e
            time.sleep(self._backoff * (2 ** attempt))

        assert last_exc is not None
        raise TransportError(str(last_exc))


class AsyncHttpTransport:
    def __init__(
        self,
        timeout: float = 5.0,
        retries: int = 3,
        backoff_factor: float = 0.5,
        client: Optional[httpx.AsyncClient] = None,
    ):
        self._timeout = timeout
        self._retries = retries
        self._backoff = backoff_factor
        self._client = client or httpx.AsyncClient(timeout=self._timeout)

    async def post_json(self, base_url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Async 버전 – POST + URL query string 방식
        """
        from asyncio import sleep
        last_exc = None
        query = urlencode(params, doseq=True)
        url = f"{base_url}?{query}"

        for attempt in range(self._retries):
            try:
                r = await self._client.post(url, headers={"Content-Type": "application/json"})
                r.raise_for_status()
                ctype = r.headers.get("content-type", "")
                if "application/json" not in ctype:
                    text = r.text.strip()
                    return {"SVC_RT": "9999", "SVC_MSG": "NON_JSON_RESPONSE", "DATAS": text}
                return r.json()
            except httpx.TimeoutException as e:
                last_exc = e
                if attempt == self._retries - 1:
                    raise TimeoutError(str(e)) from e
            except (httpx.RequestError, json.JSONDecodeError) as e:
                last_exc = e
                if attempt == self._retries - 1:
                    raise TransportError(str(e)) from e
            await sleep(self._backoff * (2 ** attempt))

        assert last_exc is not None
        raise TransportError(str(last_exc))
