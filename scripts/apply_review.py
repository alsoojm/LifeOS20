"""Apply an approved review sheet (CSV export) as logged moves.

Usage: python apply_review.py <review.csv> --log <Move-Log.csv> [--dry-run] [--batch NAME]

Columns used: ID, Current Path, Proposed Name, Proposed Location, Decision.
Only rows whose Decision is "Approve" or "Change" move. Blank rows never move.
"""
import argparse
import csv
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drivekit.mover import MoveError, move_file  # noqa: E402

MOVE = {"approve", "change"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("sheet")
    ap.add_argument("--log", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--batch", default=datetime.now().strftime("review-%Y%m%d-%H%M%S"))
    a = ap.parse_args()

    errors = 0
    with open(a.sheet, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row.get("Decision", "").strip().lower() not in MOVE:
                continue
            src = Path(row["Current Path"])
            dest = Path(row["Proposed Location"]) / (row.get("Proposed Name") or src.name)
            if a.dry_run:
                print(f"would move: {src} -> {dest}")
                continue
            try:
                move_file(src, dest, batch=a.batch, log_path=a.log)
                print(f"moved: {src} -> {dest}")
            except MoveError as e:
                errors += 1
                print(f"skipped row {row.get('ID')}: {e}", file=sys.stderr)
    if not a.dry_run:
        print(f"batch: {a.batch} (undo with drivekit.mover.undo_batch)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
