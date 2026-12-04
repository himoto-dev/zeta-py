"""チャット生成ストリーム（実測ベース・確定版）。

2026-12-04 に実通信で確定した仕様:

    POST /v1/rooms/:roomId/messages/stream
      Headers: Authorization: Bearer <token>
               Accept: text/event-stream
               Content-Type: application/json
               X-Client-Type: web / X-Device-Type: pc_web
               X-Client-Version: 3.53.64 / X-Client-Native-Version: 3.53.64
               X-User-Language: JAPANESE
      Body:    {"type": "TEXT", "text": "..."}      ← {"data": ...} ラップではない
      Response: text/event-stream

        data:{"event":"IN_PROGRESS","chunkMessage":{"contents":[...]},"index":null}
        data:{"event":"IN_PROGRESS","chunkMessage":{"contents":[...]},"index":null}
        ...
        data:{"event":"CHAT_COMPLETE","replyMessage":{...},"requestMessage":{...}}

重要な性質:
  * `chunkMessage.contents[*].text` は **累積**（前回までの本文を含む）。追記ではなく置換。
  * IN_PROGRESS は 30〜40 回程度、20 秒前後で CHAT_COMPLETE に到達。
  * CHAT_COMPLETE の replyMessage が確定メッセージ（MessageApiDto と同形）。
  * 判定キーは `event`（大文字スネーク）。
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, AsyncIterator, Iterable, Iterator

EVENT_FIELDS: dict[str, tuple[str, ...]] = {
    "IN_PROGRESS": ("chunkMessage", "index"),
    "CHAT_COMPLETE": ("replyMessage", "requestMessage"),
    "CANDIDATE_COMPLETE": ("candidate",),
    "CHAT_ERROR": (),
    "DETECT_ABUSING": ("penalty",),
    "CYOA_STREAM": ("data",),
    "PLUGIN_STREAM": ("data",),
    "AUTO_PAYMENT_REQUESTED": (),
    "AUTO_PAYMENT_CHARGED": (),
}

_DISCRIMINATORS = ("event", "type", "kind")


@dataclass
class ChatEvent:
    kind: str
    payload: dict[str, Any] = field(default_factory=dict)

    def get(self, key: str, default: Any = None) -> Any:
        return self.payload.get(key, default)


def _contents_text(contents: Iterable[dict[str, Any]] | None) -> str:
    if not contents:
        return ""
    out = []
    for c in contents:
        t = c.get("text")
        if isinstance(t, str):
            out.append(t)
    return "".join(out)


@dataclass
class ChatAssembly:
    """ストリームを畳んで最終メッセージにする。

    IN_PROGRESS の contents は累積なので「置換」で保持する。
    """

    contents: list[dict[str, Any]] = field(default_factory=list)
    reply_message: dict[str, Any] | None = None
    request_message: dict[str, Any] | None = None
    candidate: Any = None
    error: dict[str, Any] | None = None
    penalty: Any = None
    finished: bool = False
    chunks: int = 0
    events: list[ChatEvent] = field(default_factory=list)

    @property
    def text(self) -> str:
        if self.reply_message:
            return _contents_text(self.reply_message.get("contents"))
        return _contents_text(self.contents)

    @property
    def speakers(self) -> list[tuple[str, str]]:
        """(speakerName, text) のリスト。"""
        src = self.reply_message.get("contents") if self.reply_message else self.contents
        return [(c.get("speakerName", ""), c.get("text", "")) for c in (src or [])]

    def feed(self, ev: ChatEvent) -> "ChatAssembly":
        self.events.append(ev)
        kind = ev.kind
        if kind == "IN_PROGRESS":
            self.chunks += 1
            msg = ev.get("chunkMessage") or {}
            if isinstance(msg.get("contents"), list):
                self.contents = msg["contents"]
        elif kind == "CHAT_COMPLETE":
            self.reply_message = ev.get("replyMessage")
            self.request_message = ev.get("requestMessage")
            self.finished = True
        elif kind == "CANDIDATE_COMPLETE":
            self.candidate = ev.get("candidate")
        elif kind in ("CHAT_ERROR", "ERROR"):
            self.error = ev.payload
            self.finished = True
        elif kind in ("DETECT_ABUSING", "CHAT_DETECT_ABUSING"):
            self.penalty = ev.get("penalty")
            self.finished = True
        return self


def parse_event(obj: dict[str, Any]) -> ChatEvent | None:
    if not isinstance(obj, dict):
        return None
    for key in _DISCRIMINATORS:
        raw = obj.get(key)
        if isinstance(raw, str):
            return ChatEvent(raw.upper(), obj)
    if "chunkMessage" in obj:
        return ChatEvent("IN_PROGRESS", obj)
    if "replyMessage" in obj:
        return ChatEvent("CHAT_COMPLETE", obj)
    return None


# ---------------------------------------------------------------------------
# フレーミング（SSE）
# ---------------------------------------------------------------------------

def iter_sse_lines(lines: Iterable[str]) -> Iterator[dict[str, Any]]:
    for line in lines:
        if not line:
            continue
        if line.startswith("data:"):
            raw = line[5:].strip()
            if not raw or raw == "[DONE]":
                continue
            try:
                yield json.loads(raw)
            except json.JSONDecodeError:
                continue


async def iter_stream(response: Any) -> AsyncIterator[ChatEvent]:
    """httpx のストリーミングレスポンスから ChatEvent を順次返す。"""
    buffer: list[str] = []
    async for line in response.aiter_lines():
        buffer.append(line)
        if line.startswith("data:"):
            raw = line[5:].strip()
            if not raw or raw == "[DONE]":
                continue
            try:
                obj = json.loads(raw)
            except json.JSONDecodeError:
                continue
            ev = parse_event(obj)
            if ev is not None:
                yield ev
