"""チャット送信（SSE）の高レベル API。"""
from __future__ import annotations

from typing import Any, AsyncIterator

from .errors import ApiError
from .stream import ChatAssembly, ChatEvent, iter_stream


async def send_message(
    transport: Any,
    room_id: str,
    text: str,
    *,
    message_type: str = "TEXT",
    assembly: ChatAssembly | None = None,
) -> AsyncIterator[ChatEvent]:
    """メッセージを送信し、SSE イベントを順次返す。

    ```python
    asm = ChatAssembly()
    async for ev in send_message(z.transport, room_id, "おはよう", assembly=asm):
        print(ev.kind, len(asm.text))
    print(asm.text)          # 完成テキスト
    print(asm.reply_message) # 確定 MessageApiDto
    ```
    """
    if assembly is None:
        assembly = ChatAssembly()
    if not text.strip():
        raise ValueError("empty message")

    async with transport.stream(
        "POST",
        "/v1/rooms/:roomId/messages/stream",
        pathParams={"roomId": room_id},
        json={"type": message_type, "text": text},
        accept="text/event-stream",
    ) as resp:
        if resp.status_code >= 400:
            body = await resp.aread()
            raise ApiError(f"stream failed: {resp.status_code}",
                           status=resp.status_code, payload=body[:500].decode("utf-8", "replace"))
        async for ev in iter_stream(resp):
            assembly.feed(ev)
            yield ev


async def send_message_collect(transport: Any, room_id: str, text: str, **kw: Any) -> ChatAssembly:
    """イベントを捨てて最終結果だけ返す。"""
    asm = ChatAssembly()
    async for _ in send_message(transport, room_id, text, assembly=asm, **kw):
        pass
    return asm
