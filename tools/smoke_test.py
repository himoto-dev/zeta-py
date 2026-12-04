"""ネットワーク不要の自己検査。"""
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))

from zetapy import ZetaClient, build_path
from zetapy.endpoints import API
import zetapy.models_generated as mg


def main() -> int:
    checks = 0
    assert len(API) == 397, len(API)
    checks += 1

    assert build_path("/v1/rooms/:roomId/messages", {"roomId": "r1"}) == "/v1/rooms/r1/messages"
    checks += 1

    try:
        build_path("/v1/rooms/:roomId/messages")
    except ValueError:
        checks += 1
    else:
        raise AssertionError("expected ValueError for missing path param")

    z = ZetaClient()
    h = z.transport.default_headers()
    assert h["X-Client-Type"] == "app" and h["X-Device-Type"] == "android"
    assert "X-Sticky" in h and "X-Client-Version" in h
    checks += 1

    assert hasattr(mg, "RoomApiDto")
    assert "last_message" in mg.RoomApiDto.model_fields
    checks += 1

    # 全エンドポイントのパスがテンプレートとして妥当か
    for name, ep in API.items():
        assert ep.path.startswith("/"), (name, ep.path)
        assert ep.method in {"GET", "POST", "PUT", "PATCH", "DELETE"}, (name, ep.method)
    checks += 1

    print(f"smoke test OK ({checks} checks, {len(API)} endpoints)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
