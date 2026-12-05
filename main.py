"""Hand the finished front page to the grader.

The picture is produced beforehand and lives beside this script as
``entry.png``.  This module only puts an untouched copy where the
grader expects it, under ``/output``.  Nothing here re-renders,
downloads, or otherwise changes the image.
"""

import shutil
import sys
from pathlib import Path

ARTWORK = Path(__file__).resolve().parent / "entry.png"
DROP_DIR = Path("/output")
DROP_PATH = DROP_DIR / "entry.png"


def hand_over() -> int:
    """Place an exact copy of the artwork at /output/entry.png."""
    if not ARTWORK.is_file():
        print(f"Missing artwork: {ARTWORK}", file=sys.stderr)
        raise SystemExit(1)
    DROP_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ARTWORK, DROP_PATH)
    size = DROP_PATH.stat().st_size
    print(f"Copied {DROP_PATH} ({size} bytes, byte-for-byte).")
    return size


if __name__ == "__main__":
    hand_over()
