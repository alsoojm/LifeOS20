"""File name rules: Date_Subject_Detail.ext

Parts are separated by single underscores. Words inside a part are joined
by hyphens. No spaces. The date part is optional, and when present it is
YYYY, YYYY-MM or YYYY-MM-DD and must be a real date. Drafts may end with
_v01, _v02 and so on. "Final", "New" and "Copy" are not allowed as parts.
"""
from __future__ import annotations

import re
from datetime import date

_DATE = re.compile(r"^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$")
_VERSION = re.compile(r"^v\d{2}$")
_BANNED = {"final", "new", "copy"}


def _valid_date(part: str) -> bool | None:
    """True for a valid date, False for a malformed date, None if not a date."""
    m = _DATE.match(part)
    if not m:
        return None
    y, mo, d = m.groups()
    try:
        date(int(y), int(mo or 1), int(d or 1))
    except ValueError:
        return False
    return True


def is_valid_file_name(name: str) -> bool:
    if " " in name or "." not in name.strip("."):
        return False
    stem, ext = name.rsplit(".", 1)
    if not ext or not stem:
        return False
    parts = stem.split("_")
    if any(p == "" for p in parts):
        return False
    first = _valid_date(parts[0])
    if first is False:
        return False
    body = parts[1:] if first else parts
    if body and _VERSION.match(body[-1]):
        body = body[:-1]
    if not body:
        return False
    for p in body:
        if p.lower() in _BANNED:
            return False
        if p.startswith("-") or p.endswith("-") or "--" in p:
            return False
    return True
