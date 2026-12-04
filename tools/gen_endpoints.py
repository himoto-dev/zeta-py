"""api_catalog.tsv (+ api_params.tsv) -> zetapy/endpoints.py

使い方:
    python tools/gen_endpoints.py --catalog catalog.tsv [--params params.tsv] [--out zetapy/endpoints.py]
"""
from __future__ import annotations

import argparse
import csv
import re

VALID_METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE"}
TOKEN = re.compile(r"^[a-z][A-Za-z0-9_]*$")


def split_keys(cell: str) -> list[str]:
    cell = (cell or "").strip()
    if cell in {"", "-", "?", "no-ref"}:
        return []
    out = []
    for part in re.split(r"[,;\s]+", cell):
        part = part.split("(")[0].strip()
        if TOKEN.match(part):
            out.append(part)
    return sorted(set(out))


def load_params(path: str | None) -> dict[str, dict[str, list[str]]]:
    extra: dict[str, dict[str, list[str]]] = {}
    if not path:
        return extra
    with open(path, encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            name = (row.get("name") or "").strip()
            if not name:
                continue
            extra[name] = {
                "path": split_keys(row.get("path_params", "")),
                "query": split_keys(row.get("query_keys", "")),
                "body": split_keys(row.get("body_keys", "")),
            }
    return extra


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", required=True, help="api_catalog.tsv")
    ap.add_argument("--params", default=None, help="api_params.tsv (任意)")
    ap.add_argument("--out", required=True, help="zetapy/endpoints.py")
    args = ap.parse_args()

    extra = load_params(args.params)
    rows = []
    with open(args.catalog, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["method"].strip().upper() in VALID_METHODS and row["name"].strip():
                rows.append(row)

    lines = [
        '"""API カタログ (自動生成)。',
        "",
        "元:",
        "  api_catalog.tsv  … name / method / path / responseClass",
        "  api_params.tsv   … 復元できた path/query/body キー",
        '"""',
        "from __future__ import annotations",
        "",
        "from dataclasses import dataclass",
        "",
        "",
        "@dataclass(frozen=True)",
        "class Endpoint:",
        "    name: str",
        "    method: str",
        "    path: str",
        "    response_class: str | None = None",
        "    path_params: tuple[str, ...] = ()",
        "    query_keys: tuple[str, ...] = ()",
        "    body_keys: tuple[str, ...] = ()",
        "",
        "    def required_path_params(self) -> tuple[str, ...]:",
        "        if self.path_params:",
        "            return self.path_params",
        "        import re",
        "        return tuple(re.findall(r':([A-Za-z_][A-Za-z0-9_]*)', self.path))",
        "",
        "",
        "API: dict[str, Endpoint] = {",
    ]
    for row in sorted(rows, key=lambda x: x["name"]):
        name = row["name"].strip()
        resp = row["responseClass"].strip()
        resp_repr = repr(resp) if resp else "None"
        info = extra.get(name, {})
        line = f'    "{name}": Endpoint({name!r}, {row["method"].strip().upper()!r}, {row["path"]!r}, {resp_repr}'
        for key in ("path", "query", "body"):
            vals = tuple(info.get(key, ()))
            if vals:
                line += f", {key}_params={vals!r}" if key == "path" else f", {key}_keys={vals!r}"
        line += "),"
        lines.append(line)
    lines.append("}")
    lines.append("")
    lines.append(f"# total: {len(rows)} endpoints")

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {args.out} ({len(rows)} endpoints)")


if __name__ == "__main__":
    main()
