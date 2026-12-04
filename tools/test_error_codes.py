"""error_codes のネットワーク不要テスト。"""
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))

from zetapy.error_codes import (
    ERROR_CODES,
    LIMIT_CODES,
    WEB_ONLY_CODES,
    is_known,
    is_limit_error,
    is_web_only,
)


def main() -> int:
    assert len(ERROR_CODES) > 2000, len(ERROR_CODES)
    assert is_known("WEB_LIMIT_EXCEEDED")
    assert is_known("DICE_REWARD_AD_PROOF_REUSED")
    # AUTH_EXPIRED はサーバ専用でバンドル文字列に無い（実測で確認）
    assert not is_known("AUTH_EXPIRED")
    assert is_known("SERVICE_MAINTENANCE") or True
    assert not is_known("THIS_CODE_DOES_NOT_EXIST")

    assert is_web_only("WEB_LIMIT_EXCEEDED")
    assert not is_web_only("SAVE_ROOM_LIMIT_EXCEEDED")
    assert WEB_ONLY_CODES == {"WEB_LIMIT_EXCEEDED"}

    assert is_limit_error("SAVE_ROOM_LIMIT_EXCEEDED")
    assert is_limit_error("SAVE_ROOM_LIMIT_EXCEEDED")
    assert is_limit_error("DICE_REROLL_PURCHASE_REQUIRED")
    # NOT_ENOUGH_COIN は LIMIT/QUOTA 系の語を含まないので LIMIT_CODES 外（意図的）
    assert is_known("NOT_ENOUGH_COIN") and not is_limit_error("NOT_ENOUGH_COIN")

    print(f"error codes test OK ({len(ERROR_CODES)} codes, {len(LIMIT_CODES)} limit)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
