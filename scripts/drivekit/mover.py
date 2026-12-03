"""Safe, logged file moves.

move_file never overwrites. Every move is appended to a CSV log so a whole
batch can be undone with undo_batch.
"""
from __future__ import annotations

import csv
import shutil
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ["batch", "time_utc", "source", "destination"]


class MoveError(Exception):
    pass


def _append_log(log_path: Path, row: dict) -> None:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    new = not log_path.exists()
    with log_path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def move_file(source, destination, batch: str, log_path) -> Path:
    src, dest = Path(source), Path(destination)
    if not src.exists():
        raise MoveError(f"Source does not exist: {src}")
    if dest.exists():
        raise MoveError(f"Destination already exists, refusing to overwrite: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dest))
    _append_log(log_path, {
        "batch": batch,
        "time_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": str(src),
        "destination": str(dest),
    })
    return dest


def undo_batch(batch: str, log_path) -> int:
    """Move every file in a batch back, newest first. Returns the count."""
    log_path = Path(log_path)
    with log_path.open(encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["batch"] == batch]
    count = 0
    for r in reversed(rows):
        move_file(r["destination"], r["source"], batch=f"undo-{batch}", log_path=log_path)
        count += 1
    return count
