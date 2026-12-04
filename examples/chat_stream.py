"""チャット送信（SSE）の例。"""
import asyncio
import os

from zetapy import ChatAssembly, ZetaClient


async def main() -> None:
    token = os.environ["ZETA_ACCESS_TOKEN"]
    room_id = os.environ["ZETA_ROOM_ID"]

    async with ZetaClient(language="ja", profile="web") as z:
        z.transport.set_access_token(token)

        asm = ChatAssembly()
        async for ev in z.rooms.send(room_id, "おはよう。今日は何をする？", assembly=asm):
            if ev.kind == "IN_PROGRESS":
                print(f"\r{len(asm.text):4d} chars", end="", flush=True)

        print()
        for speaker, text in asm.speakers:
            print(f"[{speaker}] {text[:60]}")


if __name__ == "__main__":
    asyncio.run(main())
