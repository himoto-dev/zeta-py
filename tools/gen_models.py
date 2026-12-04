"""dto_fields.tsv -> zetapy/models_generated.py

使い方:
    python tools/gen_models.py --src dto_fields.tsv --out zetapy/models_generated.py
"""
from __future__ import annotations

import argparse
import csv
import keyword
import re

RESERVED = {"None", "True", "False"}


def snake(name: str) -> str:
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    s2 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1)
    out = s2.lower()
    if out in {"id", "class", "in", "from", "type", "import", "global", "pass"}:
        out += "_"
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, help="dto_fields.tsv")
    ap.add_argument("--out", required=True, help="zetapy/models_generated.py")
    args = ap.parse_args()

    rows: list[tuple[str, list[str]]] = []
    with open(args.src, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            rows.append((row["class"], [x for x in row["fields"].split(",") if x]))

    seen: set[str] = set()
    clean: list[tuple[str, list[str]]] = []
    for cls, fields in rows:
        if cls in seen:
            continue
        seen.add(cls)
        if not cls.isidentifier() or keyword.iskeyword(cls) or cls in RESERVED:
            cls = "_" + cls.replace("-", "_")
        clean.append((cls, fields))

    lines = [
        '"""DTO モデル (自動生成)。元: dto_fields.tsv"""',
        "from __future__ import annotations",
        "",
        "from typing import Any, Optional",
        "",
        "from pydantic import Field",
        "",
        "from .models import ZetaModel",
        "",
    ]
    for cls, fields in clean:
        if not fields:
            lines.append(f"class {cls}(ZetaModel):\n    pass\n")
            continue
        lines.append(f"class {cls}(ZetaModel):")
        for fld in fields:
            lines.append(f"    {snake(fld)}: Optional[Any] = Field(default=None, alias={fld!r})")
        lines.append("")

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"wrote {args.out} ({len(clean)} classes)")


if __name__ == "__main__":
    main()
