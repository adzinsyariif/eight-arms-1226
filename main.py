#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — write the bundled illustration to /output/entry.png.

The picture (entry.png, 1024x1024) ships beside this script. It is resolved
relative to the script's own location, never the caller's working directory,
so the program works from any folder the harness runs it in.
"""

import shutil
import struct
from pathlib import Path

EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # gate limit: 1 MiB


def check_png(path: Path) -> None:
    """Fail loudly if the bundled picture is not the gated 1024x1024 PNG."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG with an IHDR header")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"{path} is {width}x{height}, expected 1024x1024")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled picture missing: {source}")
    check_png(source)
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
