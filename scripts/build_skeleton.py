"""Create the area folders under a root. Only adds what is missing.

Usage: python build_skeleton.py <drive-root>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drivekit.skeleton import build_skeleton  # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for p in build_skeleton(sys.argv[1]):
        print(f"created: {p}")
