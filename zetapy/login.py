"""ブラウザでログインしてトークンを取得する（ライブラリ専用プロファイル用）。

設計メモ:
    リフレッシュトークンは **単回使用** で、しかも 1 本しかない。
    人のブラウザと同じプロファイルを使い回すと、どちらかが更新した時点で
    もう片方が死ぬ（`401 AUTH_EXPIRED`）。

    したがって **ライブラリ専用のプロファイルディレクトリ**を作り、
    そこで一度だけログインして、以降のローテーションはライブラリが所有する。
    人のブラウザ側は触らないので壊れない。

使い方（CLI）:
    python -m zetapy.login --profile ./profile_lib --out ./tokens.json
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import time
from typing import Any

from .errors import AuthError

DEFAULT_LOGIN_URL = "https://zeta-ai.io/ja/login"
COOKIE_ACCESS = "TOKEN"
COOKIE_REFRESH = "REFRESH_TOKEN"


def _chromium_kwargs(profile_dir: str, headless: bool) -> dict[str, Any]:
    kw: dict[str, Any] = dict(
        user_data_dir=profile_dir,
        headless=headless,
        locale="ja-JP",
        viewport={"width": 1180, "height": 860},
        args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
    )
    if any(os.path.exists(p) for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    )):
        kw["channel"] = "chrome"
    return kw


async def login_via_browser(
    profile_dir: str,
    *,
    url: str = DEFAULT_LOGIN_URL,
    headless: bool = False,
    timeout: float = 600.0,
    poll: float = 3.0,
) -> dict[str, str]:
    """ブラウザを開いてログインを待ち、Cookie からトークンを取り出す。

    戻り値: {"access_token": ..., "refresh_token": ...}
    """
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:  # pragma: no cover
        raise AuthError('playwright is required: pip install "zeta-py[browser]"') from exc

    os.makedirs(profile_dir, exist_ok=True)
    deadline = time.time() + timeout

    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(**_chromium_kwargs(profile_dir, headless))
        try:
            page = ctx.pages[0] if ctx.pages else await ctx.new_page()
            await page.goto(url, wait_until="domcontentloaded", timeout=60000)
            print("ブラウザでログインしてください（完了すると自動で閉じます）...", flush=True)

            tokens: dict[str, str] = {}
            while time.time() < deadline:
                cookies = {c["name"]: c["value"] for c in await ctx.cookies()}
                if cookies.get(COOKIE_ACCESS):
                    tokens = {
                        "access_token": cookies[COOKIE_ACCESS],
                        "refresh_token": cookies.get(COOKIE_REFRESH, ""),
                    }
                    # ログイン直後は Cookie 反映が遅れることがあるので少し待つ
                    await asyncio.sleep(2)
                    cookies = {c["name"]: c["value"] for c in await ctx.cookies()}
                    tokens["access_token"] = cookies.get(COOKIE_ACCESS, tokens["access_token"])
                    tokens["refresh_token"] = cookies.get(COOKIE_REFRESH, tokens["refresh_token"])
                    break
                await asyncio.sleep(poll)
        finally:
            try:
                await ctx.close()
            except Exception:
                pass

    if not tokens.get("access_token"):
        raise AuthError("login timeout: no TOKEN cookie")
    return tokens


def save_tokens(path: str, tokens: dict[str, str], device_id: str | None = None) -> None:
    payload = dict(tokens)
    if device_id:
        payload["device_id"] = device_id
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)


def main() -> None:
    ap = argparse.ArgumentParser(description="browser login -> tokens.json")
    ap.add_argument("--profile", required=True, help="library-owned browser profile dir")
    ap.add_argument("--out", required=True, help="tokens.json")
    ap.add_argument("--url", default=DEFAULT_LOGIN_URL)
    ap.add_argument("--headless", action="store_true")
    ap.add_argument("--timeout", type=float, default=600.0)
    args = ap.parse_args()

    tokens = asyncio.run(login_via_browser(args.profile, url=args.url,
                                           headless=args.headless, timeout=args.timeout))
    save_tokens(args.out, tokens)
    print(f"saved: {args.out} (access={len(tokens['access_token'])} chars, "
          f"refresh={'yes' if tokens.get('refresh_token') else 'no'})")


if __name__ == "__main__":
    main()
