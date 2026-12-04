"""Zeta API のエラーモデル。

観測事実:
  - エラーボディは {"code": "<業務コード>", "message": "..."} 形式 (bundle_decompiled.js L1053074, L1053094)
  - 5xx かつ code != ServiceMaintenance の一部は "feature handled" として再スローのみ
  - ZLABS_* 系は AI 基盤由来の業務エラー (L610740 付近)
"""
from __future__ import annotations

from typing import Any


class ZetaError(Exception):
    """基底例外。"""

    def __init__(self, message: str, *, status: int | None = None, code: str | None = None,
                 payload: Any = None, request_id: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.payload = payload
        self.request_id = request_id

    def __str__(self) -> str:  # pragma: no cover - 表示用
        bits = [self.message]
        if self.status is not None:
            bits.append(f"status={self.status}")
        if self.code:
            bits.append(f"code={self.code}")
        if self.request_id:
            bits.append(f"request_id={self.request_id}")
        return " | ".join(bits)


class TransportError(ZetaError):
    """ネットワーク/タイムアウト等。"""


class AuthError(ZetaError):
    """認証・トークン更新の失敗。"""


class ApiError(ZetaError):
    """API が返した業務エラー。"""


# 代表的な業務コード（文字列から抽出したもの。全てではない）
KNOWN_CODES = {
    "ServiceMaintenance",
    "ZLABS_PROXY_UPSTREAM_ERROR",
    "ZLABS_PROXY_PAYLOAD_TOO_LARGE",
    "ZLABS_PLOT_MODERATION",
    "ZLABS_FOLLOW_NEW_PLOT",
}
