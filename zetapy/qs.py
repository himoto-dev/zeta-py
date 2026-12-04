"""qs (allowDots + arrayFormat=comma) 互換のクエリ直列化。

アプリの paramsSerializer は
    qs.stringify(params, { allowDots: true, arrayFormat: 'comma' })
(bundle_decompiled.js L607143-L607152)。
入れ子は `orderBy.property=desc`、配列は `ids=1,2,3` になる。
"""
from __future__ import annotations

from typing import Any, Iterable
from urllib.parse import quote


def _scalar(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return ""
    return str(value)


def _pairs(key: str, value: Any, out: list[tuple[str, str]], allow_dots: bool) -> None:
    if value is None:
        return
    if isinstance(value, dict):
        for k, v in value.items():
            child = f"{key}.{k}" if allow_dots else f"{key}[{k}]"
            _pairs(child, v, out, allow_dots)
    elif isinstance(value, (list, tuple)):
        items = [v for v in value if v is not None]
        if not items:
            return
        if all(not isinstance(v, (dict, list, tuple)) for v in items):
            out.append((key, ",".join(_scalar(v) for v in items)))
        else:
            for i, v in enumerate(items):
                child = f"{key}[{i}]" if not allow_dots else f"{key}[{i}]"
                _pairs(child, v, out, allow_dots)
    else:
        out.append((key, _scalar(value)))


def stringify(params: Any, *, allow_dots: bool = True, encode: bool = True) -> str:
    if not params:
        return ""
    out: list[tuple[str, str]] = []
    for k, v in dict(params).items():
        _pairs(str(k), v, out, allow_dots)
    if not out:
        return ""
    if encode:
        return "&".join(f"{quote(k, safe='[].,')}={quote(v, safe=',')}" for k, v in out)
    return "&".join(f"{k}={v}" for k, v in out)


def items(params: Any, *, allow_dots: bool = True) -> Iterable[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if params:
        for k, v in dict(params).items():
            _pairs(str(k), v, out, allow_dots)
    return out
