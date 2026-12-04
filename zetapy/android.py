"""Android (app) プロファイル向けのクライアントと、実測で確定した差異の記録。

Web 版と API は共通だが、Android アプリは次の点が異なる:

    ヘッダ
        X-Client-Type:           app
        X-Device-Type:           android
        X-Client-Version:        3.53.23      (web は 3.53.64)
        X-Client-Native-Version: 3.53.23
        X-Sticky:                <deviceUniqueId>   ← 端末ID。固定であること
        X-User-Language:         JAPANESE

    認証
        POST /v1/auth/tokens  {deviceId, type:"external", externalToken}
        externalToken は Kakao / LINE / Google / Apple の SDK が返すトークン。
        ※ Web で発行したアクセストークンでも、app ヘッダのまま通る（実測）。

    チャット
        POST /v1/rooms/:roomId/messages/stream   ← web と同じ。app ヘッダでも 200（実測）

実測メモ (2026-12-04):
    * クォータは web / app / app(X-Sticky 無し) で完全一致
      -> /v1/recommended-messages/quota = 50/50, /v2/creator-assistant/quota = 各5/5
    * フィーチャーフラグ 144 件も完全一致
    * GET 45 本のスイープで差分は 2 本のみ:
        /v1/banners        app は 2 件多い（アプリ限定のプロモ枠）
        /v1/discovery-tab  requestId 以外は同一
    -> クライアント種別で「機能制限」は変わらない（制限はアカウント/プラン単位）
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .client import ZetaClient
from .config import APP_VERSION, NATIVE_VERSION, PROFILES

ANDROID_CLIENT_TYPE = "app"
ANDROID_DEVICE_TYPE = "android"


@dataclass(frozen=True)
class MessageRoute:
    """メッセージ系ルートの実測結果。"""

    method: str
    path: str
    status: int
    meaning: str


# 2026-12-04 実測（認証あり・app ヘッダ）
MESSAGE_ROUTES: tuple[MessageRoute, ...] = (
    MessageRoute("POST", "/v1/rooms/:roomId/messages/stream", 200, "送信（SSE）。これが正"),
    MessageRoute("POST", "/v1/rooms/:roomId/messages", 405, "ルート無し（GET のみ）"),
    MessageRoute("PUT", "/v1/rooms/:roomId/messages/:messageId", 401, "存在する（認証必須）"),
    MessageRoute("PUT", "/v1/rooms/:roomId/messages/generating-message", 400,
                 "存在する（ボディ形式が別。TEMP_MESSAGE_ID と一致）"),
    MessageRoute("POST", "/v1/rooms/:roomId/messages/generate", 405, "ルート無し"),
    MessageRoute("POST", "/v1/rooms/:roomId/chat", 404, "ルート無し"),
)


def android_headers(device_id: str, *, language: str = "ja") -> dict[str, str]:
    """Android アプリが送るヘッダ一式。"""
    prof = PROFILES["android"]
    return {
        "X-Client-Type": prof["X-Client-Type"],
        "X-Device-Type": prof["X-Device-Type"],
        "X-Client-Version": APP_VERSION,
        "X-Client-Native-Version": NATIVE_VERSION,
        "X-User-Language": prof["language_enum"].get(language, language.upper()),
        "X-Sticky": device_id,
    }


class AndroidClient(ZetaClient):
    """Android プロファイル固定のクライアント。

    ```python
    async with AndroidClient(language="ja") as a:
        a.auth.load_tokens_file("tokens.json")   # device_id も復元される
        print(a.transport.sticky)                # X-Sticky
        asm = a.chat(room_id, "こんばんは")
        print(await asm)
    ```
    """

    def __init__(self, **kwargs: Any) -> None:
        kwargs.setdefault("profile", "android")
        kwargs.setdefault("client_version", APP_VERSION)
        super().__init__(**kwargs)

    # --- 端末ID ---------------------------------------------------------
    @property
    def device_id(self) -> str | None:
        return self.transport.sticky

    def persist(self, path: str) -> None:
        """トークンと device_id を保存（次回も同じ X-Sticky を使う）。"""
        self.auth.save_tokens(path)

    # --- チャット -------------------------------------------------------
    def chat(self, room_id: str, text: str, **kwargs: Any) -> Any:
        """SSE イベントの非同期イテレータを返す（`assembly=` で集約できる）。"""
        return self.rooms.send(room_id, text, **kwargs)

    async def ask(self, room_id: str, text: str, **kwargs: Any) -> str:
        """送信して完成テキストだけ返す簡易版。"""
        from .chat import send_message_collect

        asm = await send_message_collect(self.transport, room_id, text, **kwargs)
        return asm.text
