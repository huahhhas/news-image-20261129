#!/usr/bin/env python3
"""news-image-20261129 — copy the finished front page to the output dir.

The artwork itself is baked into entry.png, which ships beside this
script in the repository. This program does no drawing and no network:
it verifies the bundled PNG, then streams its bytes unchanged to
$MAKEFUN_OUTPUT_DIR/entry.png, so every run produces identical output.
"""
import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
CHUNK = 65536


class EntryError(RuntimeError):
    """Raised when the bundled image or the output location is unusable."""


def bundled_image() -> Path:
    """Locate entry.png next to this script, wherever it is run from."""
    here = Path(__file__).resolve().parent
    candidate = here / "entry.png"
    if not candidate.is_file():
        raise EntryError(f"bundled image missing: {candidate}")
    return candidate

def check_png(path: Path) -> int:
    """Confirm the file is a whole PNG and return its byte size."""
    with path.open("rb") as handle:
        head = handle.read(len(PNG_MAGIC))
        if head != PNG_MAGIC:
            raise EntryError(f"{path} does not start with a PNG signature")
        handle.seek(0, os.SEEK_END)
        size = handle.tell()
    if size > 1024 * 1024:
        raise EntryError(f"{path} is {size} bytes, over the 1 MiB limit")
    if size == 0:
        raise EntryError(f"{path} is empty")
    return size


def output_path() -> Path:
    """Resolve the output file from MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise EntryError("MAKEFUN_OUTPUT_DIR is not set")
    target = Path(out_dir) / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def copy_bytes(source: Path, target: Path) -> int:
    """Stream source to target byte-for-byte; return bytes written."""
    written = 0
    with source.open("rb") as src, target.open("wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
            written += len(block)
    return written

def run() -> int:
    source = bundled_image()
    expected = check_png(source)
    target = output_path()
    written = copy_bytes(source, target)
    if written != expected:
        raise EntryError(
            f"short write: {written} of {expected} bytes to {target}")
    if target.stat().st_size != expected:
        raise EntryError(f"output size mismatch for {target}")
    print(f"wrote {target} ({written} bytes)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(run())
    except EntryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
