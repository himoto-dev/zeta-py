"""主要エンドポイントの型付きラッパ（手書き）。

全 397 件は client.call("<apiName>", ...) で叩ける。ここは頻用のものだけ。
"""
from __future__ import annotations

from typing import Any, Mapping

from .client import ZetaClient


class AuthApi:
    def __init__(self, client: ZetaClient) -> None:
        self._c = client

    async def issue_token(self, data: Mapping[str, Any]) -> Any:
        """POST /v1/auth/tokens  raw（type を自分で指定する場合）"""
        return await self._c.call("issueTokenApi", data={"data": dict(data)})

    async def tokens(self) -> Any:
        return await self._c.call("issueTokenApi")

    async def connected_platforms(self) -> Any:
        return await self._c.call("getConnectedExternalPlatformsApi")

    async def sso_code(self) -> Any:
        return await self._c.call("generateSsoCodeApi", data={"data": {}})


class UsersApi:
    def __init__(self, client: ZetaClient) -> None:
        self._c = client

    async def me(self) -> Any:
        return await self._c.call("getProfileApi")

    async def check_signup(self, external_token: str) -> Any:
        return await self._c.call("checkSignupApi", data={"data": {"externalToken": external_token}})

    async def create(self, payload: Mapping[str, Any]) -> Any:
        return await self._c.call("createUserApi", data={"data": dict(payload)})

    async def patch_me(self, payload: Mapping[str, Any]) -> Any:
        return await self._c.call("patchUserProfileApi", data={"data": dict(payload)})

    async def logout(self) -> Any:
        return await self._c.call("logoutApi")

    async def by_username(self, username: str) -> Any:
        return await self._c.call("getUserIdByUsernameApi", path_params={"username": username})

    async def username_available(self, username: str) -> Any:
        return await self._c.call("getUsernameApi", path_params={"username": username})


class RoomsApi:
    def __init__(self, client: ZetaClient) -> None:
        self._c = client

    async def list(self, **query: Any) -> Any:
        return await self._c.call("listRoomsApi", params=query or None)

    async def get(self, room_id: str) -> Any:
        return await self._c.call("getRoomApi", path_params={"roomId": room_id})

    async def create(self, payload: Mapping[str, Any]) -> Any:
        return await self._c.call("createRoomApi", data={"data": dict(payload)})

    async def update(self, room_id: str, payload: Mapping[str, Any]) -> Any:
        return await self._c.call("updateRoomApi", path_params={"roomId": room_id},
                                  data={"data": dict(payload)})

    async def delete(self, room_id: str) -> Any:
        return await self._c.call("deleteRoomApi", path_params={"roomId": room_id})

    async def messages(self, room_id: str, **query: Any) -> Any:
        return await self._c.call("listMessagesApi", path_params={"roomId": room_id},
                                  params=query or None)

    async def model_setting(self, room_id: str) -> Any:
        return await self._c.call("getRoomModelSettingApi", path_params={"roomId": room_id})

    async def save(self, room_id: str) -> Any:
        return await self._c.call("createSavedRoomApi", path_params={"roomId": room_id})

    async def saved(self) -> Any:
        return await self._c.call("listSavedRoomsApi")

    def send(self, room_id: str, text: str, *, assembly=None):
        """メッセージ送信（SSE）。イベントを順次返す。

        ```python
        from zetapy.stream import ChatAssembly
        asm = ChatAssembly()
        async for ev in z.rooms.send(room_id, "こんにちは"):
            print(ev.kind, len(asm.text))
        print(asm.text)
        ```
        """
        from .chat import send_message
        return send_message(self._c.transport, room_id, text, assembly=assembly)

    async def send_and_wait(self, room_id: str, text: str):
        """送信して完成メッセージまで待つ。"""
        from .chat import send_message_collect
        return await send_message_collect(self._c.transport, room_id, text)


class PlotsApi:
    def __init__(self, client: ZetaClient) -> None:
        self._c = client

    async def get(self, plot_id: str) -> Any:
        return await self._c.call("getPlotApi", path_params={"plotId": plot_id})

    async def search(self, **query: Any) -> Any:
        return await self._c.call("searchPlotApi", params=query or None)

    async def create(self, payload: Mapping[str, Any]) -> Any:
        return await self._c.call("createPlotApi", data={"data": dict(payload)})
