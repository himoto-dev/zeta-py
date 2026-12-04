import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))

from zetapy import qs
from zetapy.transport import build_path

# --- qs (allowDots + comma) ------------------------------------------------
assert qs.stringify({"limit": 20}) == "limit=20"
assert qs.stringify({"orderBy": {"property": "desc"}}) == "orderBy.property=desc"
assert qs.stringify({"ids": [1, 2, 3]}) == "ids=1%2C2%2C3".replace("%2C", ",")
assert qs.stringify({"enabled": True, "x": None}) == "enabled=true"
assert qs.stringify({}) == ""

# --- path params -----------------------------------------------------------
assert build_path("/v1/rooms/:roomId/messages", {"roomId": "r1"}) == "/v1/rooms/r1/messages"
assert build_path(
    "/v1/rooms/:roomId/messages/:messageId", {"roomId": "r", "messageId": "m"}
) == "/v1/rooms/r/messages/m"
assert build_path("/v1/plots/search") == "/v1/plots/search"
try:
    build_path("/v1/rooms/:roomId/messages")
except ValueError:
    pass
else:
    raise AssertionError("missing path param should raise")

# アプリ同様、値は素の連結（エンコードしない）
assert build_path("/v1/x/:id", {"id": "a b"}) == "/v1/x/a b"

print("transport/qs test OK")
