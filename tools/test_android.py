"""Android プロファイルのネットワーク不要テスト。"""
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))

from zetapy.android import ANDROID_CLIENT_TYPE, MESSAGE_ROUTES, AndroidClient, android_headers


def main() -> int:
    h = android_headers("device-123", language="ja")
    assert h["X-Client-Type"] == "app", h
    assert h["X-Device-Type"] == "android", h
    assert h["X-User-Language"] == "JAPANESE", h
    assert h["X-Sticky"] == "device-123", h
    assert h["X-Client-Version"] == "3.53.23", h

    a = AndroidClient(language="ja", device_id="device-123")
    assert a.transport.profile == "android"
    assert a.transport.sticky == "device-123"
    assert a.device_id == "device-123"
    hdrs = a.transport.default_headers()
    assert hdrs["X-Sticky"] == "device-123" and hdrs["X-Client-Type"] == "app"

    # ルート表: 送信は /messages/stream の POST のみ 200
    ok = [r for r in MESSAGE_ROUTES if r.status == 200]
    assert len(ok) == 1 and ok[0].path.endswith("/messages/stream"), ok

    print(f"android test OK ({len(MESSAGE_ROUTES)} routes, X-Sticky 固定)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
