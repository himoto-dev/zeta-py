"""高レベルクライアント。"""
from __future__ import annotations

from typing import Any, Mapping

from .auth import AuthManager, Tokens
from .config import ENDPOINTS, APP_VERSION
from .transport import Transport


class ZetaClient:
    """Zeta API クライアント。

    使い方::

        async with ZetaClient() as z:
            await z.auth.login_external(external_token)
            me = await z.auth.me()
            rooms = await z.call("listRoomsApi", params={"limit": 20})
    """

    def __init__(self, *, base_url: str | None = None, language: str = "en",
                 device_id: str | None = None, client_version: str = APP_VERSION,
                 profile: str = "android") -> None:
        self.transport = Transport(
            base_url or ENDPOINTS.backend,
            language=language,
            client_version=client_version,
            sticky=device_id,
            profile=profile,
        )
        self.auth = AuthManager(self.transport, device_id=device_id)
        self._groups: dict[str, Any] = {}

    # ---- ブラウザプロファイル連携 ----------------------------------------
    async def load_tokens_from_profile(self, profile_dir: str, *, save_to: str | None = None,
                                       **kwargs: Any) -> Any:
        """ログイン済みブラウザプロファイルからトークンを読み込む。

        ```python
        z = ZetaClient(language="ja", profile="web")
        await z.load_tokens_from_profile(r"...\\work\\web\\pw_profile")
        me = await z.call("getProfileApi")
        ```
        """
        from .browser import tokens_from_profile

        tokens = await tokens_from_profile(profile_dir, **kwargs)
        self.auth.load_tokens(tokens.access_token, tokens.refresh_token)
        self.auth.token_file = save_to
        if save_to:
            self.auth.save_tokens()
        return tokens

    # 型付き API グループ（遅延生成）
    @property
    def users(self) -> Any:
        from .api import UsersApi
        return self._groups.setdefault("users", UsersApi(self))

    @property
    def rooms(self) -> Any:
        from .api import RoomsApi
        return self._groups.setdefault("rooms", RoomsApi(self))

    @property
    def plots(self) -> Any:
        from .api import PlotsApi
        return self._groups.setdefault("plots", PlotsApi(self))

    # カタログ駆動の汎用呼び出し
    async def call(self, api_name: str, *, path_params: Mapping[str, Any] | None = None,
                   params: Mapping[str, Any] | None = None, data: Any = None,
                   headers: Mapping[str, str] | None = None, **kw: Any) -> Any:
        from .endpoints import API

        ep = API.get(api_name)
        if ep is None:
            raise KeyError(f"unknown api: {api_name}")
        return await self.transport.request(
            ep.method, ep.path, path_params=path_params, params=params, data=data,
            headers=headers, **kw,
        )

    async def aclose(self) -> None:
        await self.transport.aclose()

    async def __aenter__(self) -> "ZetaClient":
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.aclose()
