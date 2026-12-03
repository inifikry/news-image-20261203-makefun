#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261203.

Copies the front-page image (drawn fresh for Thursday 3 December 2026
in this session) to the output directory as entry.png.

Standard library only, no network, deterministic: the same bytes are
written on every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "image.png"


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def check_image(path: Path) -> int:
    """Refuse to ship anything that is not a PNG within the bounty gate."""
    data = path.read_bytes()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("image.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("image.png exceeds 1 MiB")
    return len(data)


def main() -> None:
    size = check_image(SOURCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
