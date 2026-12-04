"""最小例: ログイン → 自分の情報 → ルーム一覧。"""
import asyncio
import os

from zetapy import ZetaClient


async def main() -> None:
    token = os.environ["ZETA_ACCESS_TOKEN"]

    async with ZetaClient(language="ja", profile="web") as z:
        z.transport.set_access_token(token)

        me = await z.call("getProfileApi")
        print("me:", me.get("name"), me.get("username"))

        rooms = await z.call("listRoomsApi", queryParams={"limit": 10})
        print("rooms:", len(rooms.get("rooms", [])))
        for r in rooms.get("rooms", [])[:5]:
            print("  -", r.get("id"), r.get("lastMessage", {}).get("contents", [{}])[0].get("text", "")[:40])


if __name__ == "__main__":
    asyncio.run(main())
