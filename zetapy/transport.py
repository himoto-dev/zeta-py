r"""HTTP トランスポート層。

静的解析で確定した仕様（work/out/API_PARAMS.md 参照）:
  - baseURL: https://api.zeta-ai.io                       (L607107)
  - 共通ヘッダ: X-Client-Type=app / X-Device-Type=android /
                X-Client-Version / X-Client-Native-Version /
                X-User-Language / X-Sticky(=deviceUniqueId)   (L607109-L607137)
  - クエリ: qs (allowDots:true, arrayFormat:'comma')          (L607143-L607152)
  - パス: url.replace(/\/:[^/]*\/g, ...) 形式でセグメント置換・エンコード無し (L706131)
  - リクエスト設定キー: {pathParams, queryParams, data, multipart, headers} (L706334)
  - Authorization: Bearer はインターセプタで付与 (L1222077)、401 で 1 回再試行
  - レスポンス: plainToInstance(responseClass, data)          (L706071)
"""
from __future__ import annotations

import asyncio
import re
import time
import uuid
from typing import Any, Callable, Mapping

import httpx

from . import qs
from .config import APP_VERSION, DEFAULT_LANGUAGE, NATIVE_VERSION, PROFILES
from .errors import ApiError, TransportError, ZetaError

# アプリ: url.replace(//:[^/]*/g, ...)  (L706131) — セグメント単位で :token を置換
_PATH_PARAM = re.compile(r"/:[^/?]*")


def build_path(template: str, path_params: Mapping[str, Any] | None = None) -> str:
    """'/v1/rooms/:roomId/messages' + {'roomId':'x'} -> '/v1/rooms/x/messages'

    アプリは値を素の文字列連結する（URL エンコードしない）。同挙動を再現。
    path_params 未指定で :token が残る場合は ValueError（アプリは残置するが、
    ライブラリとしては誤用を早期に検出する）。
    """
    if not path_params:
        if _PATH_PARAM.search(template):
            raise ValueError(f"path params missing for template: {template}")
        return template

    def repl(m: re.Match[str]) -> str:
        key = m.group(0)[2:]  # 先頭 '/:' を除去
        if key not in path_params or path_params[key] in (None, ""):
            raise ValueError(f"missing path param '{key}' for {template}")
        return "/" + str(path_params[key])

    out = _PATH_PARAM.sub(repl, template)
    if _PATH_PARAM.search(out):
        raise ValueError(f"unresolved path params in {template}: {out}")
    return out


class Transport:
    def __init__(
        self,
        base_url: str,
        *,
        language: str = DEFAULT_LANGUAGE,
        client_version: str = APP_VERSION,
        native_version: str = NATIVE_VERSION,
        sticky: str | None = None,
        timeout: float = 30.0,
        user_agent: str | None = None,
        profile: str = "android",
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.profile = profile if profile in PROFILES else "android"
        self.language = language
        self.client_version = client_version
        self.native_version = native_version
        self.sticky = sticky
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            timeout=timeout,
            headers={"User-Agent": user_agent or f"zeta-android/{client_version}"},
        )
        self._access_token: str | None = None
        self._refresh_lock = asyncio.Lock()
        self.on_unauthorized: Callable[[], Any] | None = None

    # ---- ヘッダ ----------------------------------------------------------
    def default_headers(self) -> dict[str, str]:
        prof = PROFILES[self.profile]
        lang = prof["language_enum"].get(self.language, self.language.upper())
        h = {
            "X-Client-Type": prof["X-Client-Type"],
            "X-Device-Type": prof["X-Device-Type"],
            "X-Client-Version": self.client_version if self.client_version != APP_VERSION
                               else prof["X-Client-Version"],
            "X-Client-Native-Version": self.native_version if self.native_version != NATIVE_VERSION
                                       else prof["X-Client-Native-Version"],
            "X-User-Language": lang,
        }
        if self.profile == "android" and self.sticky:
            h["X-Sticky"] = self.sticky
        return h

    def set_access_token(self, token: str | None) -> None:
        self._access_token = token

    def _auth_headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._access_token}"} if self._access_token else {}

    # ---- リクエスト ------------------------------------------------------
    async def request(
        self,
        method: str,
        template: str,
        *,
        pathParams: Mapping[str, Any] | None = None,
        queryParams: Mapping[str, Any] | None = None,
        data: Any = None,
        multipart: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
        # 別名（Python 風）
        path_params: Mapping[str, Any] | None = None,
        params: Mapping[str, Any] | None = None,
        send_auth: bool = True,
        _retry_auth: bool = True,
        **kwargs: Any,
    ) -> Any:
        pp = pathParams if pathParams is not None else path_params
        qp = queryParams if queryParams is not None else params
        path = build_path(template, pp)

        # トークン発行/更新では Authorization を付けてはいけない
        # （失効済みトークンを添えると 401 AUTH_EXPIRED になる）
        merged = {**self.default_headers(), **(self._auth_headers() if send_auth else {})}
        if headers:
            merged.update(headers)

        query = qs.stringify(qp) if qp else ""
        url = f"{path}?{query}" if query else path

        send_kwargs: dict[str, Any] = {"headers": merged}
        if multipart is not None:
            files, fields = _split_multipart(multipart)
            send_kwargs["data"] = fields or None
            send_kwargs["files"] = files or None
        elif data is not None:
            send_kwargs["json"] = data
        send_kwargs.update(kwargs)

        try:
            resp = await self._client.request(method, url, **send_kwargs)
        except httpx.HTTPError as exc:
            raise TransportError(f"{method} {path} failed: {exc}") from exc

        if resp.status_code == 401 and _retry_auth and self.on_unauthorized is not None:
            async with self._refresh_lock:
                await self.on_unauthorized()
            return await self.request(
                method, template, pathParams=pp, queryParams=qp, data=data,
                multipart=multipart, headers=headers, send_auth=send_auth,
                _retry_auth=False, **kwargs,
            )

        if resp.status_code >= 400:
            try:
                payload: Any = resp.json()
            except Exception:
                payload = resp.text
            code = payload.get("code") if isinstance(payload, dict) else None
            msg = payload.get("message") if isinstance(payload, dict) else str(payload)[:300]
            raise ApiError(msg or resp.reason_phrase, status=resp.status_code, code=code,
                           payload=payload, request_id=resp.headers.get("x-request-id"))

        if not resp.content:
            return None
        try:
            return resp.json()
        except Exception as exc:
            raise TransportError(f"{method} {path} returned non-JSON body") from exc

    # ショートハンド
    async def get(self, template: str, **kw: Any) -> Any:
        return await self.request("GET", template, **kw)

    async def post(self, template: str, **kw: Any) -> Any:
        return await self.request("POST", template, **kw)

    async def put(self, template: str, **kw: Any) -> Any:
        return await self.request("PUT", template, **kw)

    async def patch(self, template: str, **kw: Any) -> Any:
        return await self.request("PATCH", template, **kw)

    async def delete(self, template: str, **kw: Any) -> Any:
        return await self.request("DELETE", template, **kw)

    def stream(
        self,
        method: str,
        template: str,
        *,
        pathParams: Mapping[str, Any] | None = None,
        queryParams: Mapping[str, Any] | None = None,
        json: Any = None,
        accept: str | None = None,
        headers: Mapping[str, str] | None = None,
        **kw: Any,
    ) -> Any:
        """ストリーミング用。`async with transport.stream(...) as resp:` で使う。"""
        path = build_path(template, pathParams)
        query = qs.stringify(queryParams) if queryParams else ""
        url = f"{path}?{query}" if query else path
        merged = {**self.default_headers(), **self._auth_headers(), **(headers or {})}
        if accept:
            merged["Accept"] = accept
        if json is not None:
            merged.setdefault("Content-Type", "application/json")
        return self._client.stream(method, url, headers=merged, json=json, **kw)

    async def aclose(self) -> None:
        await self._client.aclose()

    async def __aenter__(self) -> "Transport":
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.aclose()


def _split_multipart(payload: Mapping[str, Any]) -> tuple[list[tuple[str, Any]], dict[str, str]]:
    """multipart dict を (files, fields) に分ける。bytes/tuple は file 扱い。"""
    files: list[tuple[str, Any]] = []
    fields: dict[str, str] = {}
    for key, value in payload.items():
        if isinstance(value, (bytes, bytearray)) or (
            isinstance(value, tuple) and len(value) >= 2
        ):
            files.append((key, value))
        elif value is not None:
            fields[key] = str(value)
    return files, fields


def new_device_id() -> str:
    return str(uuid.uuid4())


def now_ms() -> int:
    return int(time.time() * 1000)
