"""AndroidClient の最小例（app ヘッダ + 固定 X-Sticky）。"""
import asyncio
import os

from zetapy import AndroidClient


async def main() -> None:
    tokens = os.environ.get("ZETA_TOKENS", "tokens.json")
    room_id = os.environ["ZETA_ROOM_ID"]

    async with AndroidClient(language="ja") as a:
        a.auth.load_tokens_file(tokens)
        print("X-Sticky:", a.device_id)

        me = await a.call("getProfileApi")
        print("me:", me.get("name"))

        text = await a.ask(room_id, "アプリ版から失礼します。調子はどう？")
        print(text[:300])

        a.persist(tokens)  # device_id を保存


if __name__ == "__main__":
    asyncio.run(main())
