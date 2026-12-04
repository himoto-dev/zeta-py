"""Android プロファイル（X-Client-Type: app）で会話する例。"""
import asyncio
import os

from zetapy import ChatAssembly, ZetaClient

TOKENS = os.environ.get("ZETA_TOKENS", "tokens.json")
ROOM = os.environ["ZETA_ROOM_ID"]


async def main() -> None:
    async with ZetaClient(language="ja", profile="android") as z:
        z.auth.load_tokens_file(TOKENS)
        print("X-Sticky:", z.transport.sticky)

        asm = ChatAssembly()
        async for ev in z.rooms.send(ROOM, "アプリ版から失礼します。調子はどう？", assembly=asm):
            if ev.kind != "IN_PROGRESS":
                print("event:", ev.kind)

        for speaker, text in asm.speakers:
            print(f"[{speaker}] {text[:70]}")

        z.auth.save_tokens(TOKENS)  # device_id を保持


if __name__ == "__main__":
    asyncio.run(main())
