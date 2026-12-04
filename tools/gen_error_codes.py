"""hbc_strings.txt からエラーコード一覧を生成する。

使い方:
    python tools/gen_error_codes.py --strings hbc_strings.txt --out zetapy/error_codes.py
"""
from __future__ import annotations

import argparse
import re

PATTERN = re.compile(r"^[A-Z][A-Z0-9]*(?:_[A-Z0-9]+){2,}$")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strings", required=True, help="hbc_strings.txt (id<TAB>kind<TAB>value)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    codes = set()
    with open(args.strings, encoding="utf-8", errors="replace") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t", 2)
            if len(parts) < 3:
                continue
            value = parts[2]
            if 6 <= len(value) <= 60 and PATTERN.match(value):
                codes.add(value)

    lines = [
        '"""API のエラーコード一覧（自動生成）。',
        "",
        "元: APK の Hermes バンドル文字列テーブル（hbc_strings.txt）",
        "生成: tools/gen_error_codes.py",
        "",
        f"件数: {len(codes)}",
        '"""',
        "from __future__ import annotations",
        "",
        "ERROR_CODES: frozenset[str] = frozenset({",
    ]
    for c in sorted(codes):
        lines.append(f"    {c!r},")
    lines.append("})")
    lines.append("")
    lines.append("# 制限・課金に直結するコード（関心の高いものだけ抜粋）")
    lines.append("LIMIT_CODES: frozenset[str] = frozenset(c for c in ERROR_CODES if any(")
    lines.append('    k in c for k in ("LIMIT", "EXCEED", "QUOTA", "EXHAUSTED", "INSUFFICIENT", "REQUIRED")')
    lines.append("))")
    lines.append("")
    lines.append("")
    lines.append("def is_known(code: str) -> bool:")
    lines.append("    return code in ERROR_CODES")
    lines.append("")
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {args.out} ({len(codes)} codes)")


if __name__ == "__main__":
    main()
