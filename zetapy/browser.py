"""ログイン済みブラウザプロファイルからトークンを取り出す。

Web クライアントは Cookie にアクセストークンを保存している（キー名は
APK の静的解析で得られた `CookieName` と一致）:

    TOKEN / REFRESH_TOKEN / USER_ID / DEVICE_ID / LANGUAGE / TIMEZONE / NEED_TO_REFRESH_TOKEN

使い方::

    from zetapy.browser import tokens_from_profile

    tokens = await tokens_from_profile(r"...\\work\\web\\pw_profile")
    z.transport.set_access_token(tokens.access_token)

Playwright が必要（`pip install "zeta-py[browser]"`）。
"""
from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Any

from .errors import AuthError

COOKIE_ACCESS = "TOKEN"
COOKIE_REFRESH = "REFRESH_TOKEN"

_CHROME_PATHS = (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
)


@dataclass
class Tokens:
    access_token: str
    refresh_token: str | None = None
    expires_at: int | None = None

    @property
    def expired(self) -> bool:
        return bool(self.expires_at) and self.expires_at <= int(time.time())


def _jwt_exp(token: str) -> int | None:
    """JWT の exp を読む（署名検証はしない）。"""
    import base64
    import json

    try:
        payload = token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        return json.loads(base64.urlsafe_b64decode(payload)).get("exp")
    except Exception:
        return None


def _default_channel() -> str | None:
    return "chrome" if any(os.path.exists(p) for p in _CHROME_PATHS) else None


async def tokens_from_profile(
    profile_dir: str,
    *,
    url: str = "https://zeta-ai.io/ja",
    headless: bool = True,
    channel: str | None = None,
    timeout: float = 60.0,
) -> Tokens:
    """永続プロファイルを開いて Cookie（無ければ Authorization ヘッダ）からトークンを得る。

    ブラウザは自動で閉じる。プロファイルは変更しない（読み取りのみ）。
    """
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:  # pragma: no cover
        raise AuthError('playwright is required: pip install "zeta-py[browser]"') from exc

    if not os.path.isdir(profile_dir):
        raise AuthError(f"profile dir not found: {profile_dir}")

    captured: dict[str, str | None] = {"authorization": None}

    async with async_playwright() as p:
        kwargs: dict[str, Any] = dict(
            user_data_dir=profile_dir,
            headless=headless,
            locale="ja-JP",
            args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
        )
        ch = channel if channel is not None else _default_channel()
        if ch:
            kwargs["channel"] = ch
        ctx = await p.chromium.launch_persistent_context(**kwargs)
        try:
            page = ctx.pages[0] if ctx.pages else await ctx.new_page()

            def on_req(req: Any) -> None:
                if "api.zeta-ai.io" in req.url and not captured["authorization"]:
                    auth = req.headers.get("authorization")
                    if auth and auth.lower().startswith("bearer "):
                        captured["authorization"] = auth[7:]

            page.on("request", on_req)
            await page.goto(url, wait_until="domcontentloaded", timeout=timeout * 1000)
            await page.wait_for_timeout(4000)

            cookies = {c["name"]: c["value"] for c in await ctx.cookies()}
        finally:
            await ctx.close()

    access = cookies.get(COOKIE_ACCESS) or captured["authorization"]
    refresh = cookies.get(COOKIE_REFRESH)
    if not access:
        raise AuthError("no access token found in profile (not logged in?)")
    return Tokens(access_token=access, refresh_token=refresh, expires_at=_jwt_exp(access))
