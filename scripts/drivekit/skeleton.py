"""Create the area folders. Safe to run again: it only adds what is missing."""
from __future__ import annotations

from pathlib import Path

DEFAULT_AREAS = [
    "00 Inbox",
    "01 Career",
    "02 Finance",
    "03 Home",
    "04 Family",
    "05 Health",
    "06 Learning",
    "07 Ventures",
    "08 Travel",
    "09 Car",
    "10 Giving",
    "11 Hobbies & Media",
    "12 Photos",
    "99 Archive",
]

SYSTEM_DIRS = ["_System/Scripts", "_System/Logs", "_System/Inventory", "_System/Plans"]


def build_skeleton(root, areas=DEFAULT_AREAS) -> list[Path]:
    root = Path(root)
    created = []
    for rel in [*areas, *SYSTEM_DIRS]:
        p = root / rel
        if not p.exists():
            p.mkdir(parents=True)
            created.append(p)
    return created
