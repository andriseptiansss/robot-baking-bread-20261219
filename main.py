#!/usr/bin/env python3
"""Write the robot baker picture to /output/entry.png.

The picture ships beside this file as entry.jpg: a 1024x1024 JPEG under
the 1 MiB gate. The gate accepts a whole PNG or JPEG at that path, so
this copies the shipped bytes across unchanged.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.jpg"
DEST = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
MAX_BYTES = 1_048_576  # gate cap; shipped picture is about 224 KB


def emit() -> int:
    blob = PICTURE.read_bytes()
    if blob[:2] != b"\xff\xd8" or blob[-2:] != b"\xff\xd9":
        raise SystemExit("entry.jpg is not a whole JPEG")
    if len(blob) > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {len(blob)} bytes, over the gate")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(blob)
    return len(blob)


if __name__ == "__main__":
    size = emit()
    print(f"entry picture written to {DEST}: {size} bytes, 1024x1024 JPEG")
