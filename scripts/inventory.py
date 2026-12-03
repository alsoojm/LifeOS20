"""List every file under a folder to CSV.

Usage: python inventory.py <folder> <output.csv>
"""
import csv
import sys
from datetime import datetime
from pathlib import Path


def main(folder: str, out: str) -> None:
    root = Path(folder)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["path", "name", "extension", "size_bytes", "modified"])
        for p in sorted(root.rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                st = p.stat()
                w.writerow([str(p), p.name, p.suffix.lower(), st.st_size,
                            datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
