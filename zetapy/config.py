"""Zeta API の静的解析結果に基づく設定値。

出典: assets/index.android.bundle (Hermes v99) の ENVIRONMENT モジュール
      bundle_decompiled.js L598413 / L602330
"""
from __future__ import annotations

from dataclasses import dataclass, field

# アプリが申告するバージョン (X-Client-Version)
APP_VERSION = "3.53.23"
NATIVE_VERSION = "3.53.23"  # 実行時に上書き可 (X-Client-Native-Version)

DEFAULT_LANGUAGE = "en"
DEVICE_TYPE = "android"
CLIENT_TYPE = "app"

# 実測（Playwright で Web 版を観測, 2026-12-04）
#   X-Client-Version: 3.53.64 / X-Client-Type: web / X-Device-Type: pc_web /
#   X-User-Language: JAPANESE （言語はロケール enum の大文字表記）
WEB_APP_VERSION = "3.53.64"
WEB_CLIENT_TYPE = "web"
WEB_DEVICE_TYPE = "pc_web"

PROFILES = {
    "android": {
        "X-Client-Type": "app",
        "X-Device-Type": "android",
        "X-Client-Version": APP_VERSION,
        "X-Client-Native-Version": NATIVE_VERSION,
        "language_enum": {"ja": "JAPANESE", "en": "ENGLISH", "ko": "KOREAN"},
    },
    "web": {
        "X-Client-Type": "web",
        "X-Device-Type": "pc_web",
        "X-Client-Version": WEB_APP_VERSION,
        "X-Client-Native-Version": WEB_APP_VERSION,
        "language_enum": {"ja": "JAPANESE", "en": "ENGLISH", "ko": "KOREAN"},
    },
}


@dataclass(frozen=True)
class Endpoints:
    """アプリ内 ENVIRONMENT モジュールに直書きされていた URL 群。"""

    backend: str = "https://api.zeta-ai.io"
    web: str = "https://zeta-ai.io"
    webview: str = "https://webview.zeta-ai.io"
    creator_assistant: str = "https://creator-assistant.zeta-ai.io"
    labs: str = "https://labs.zeta-ai.io"
    event: str = "https://event.zeta-ai.io"
    emergency: str = "https://emergency.zeta-ai.io"
    code_push: str = "https://codepush.zeta-ai.io"
    support: str = "https://support.zeta-ai.io/zeta"
    image: str = "https://image.zeta-ai.io"
    event_cdn: str = "https://event-cdn.zeta-ai.io"


ENDPOINTS = Endpoints()
