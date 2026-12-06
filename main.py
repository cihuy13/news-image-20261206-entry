#!/usr/bin/env python3
"""Entry point for the 6 December 2026 world-news image.

The finished front page ships beside this file as entry.png
(1024x1024). Running the module copies it, byte for byte, to the
harness output path. Standard library only; no network.
"""
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def source_image():
    beside = Path(__file__).resolve().parent / IMAGE_NAME
    if beside.is_file():
        return beside
    return Path.cwd() / IMAGE_NAME


def output_path():
    override = os.environ.get("ENTRY_OUT")
    if override:
        return Path(override)
    harness = Path("/output")
    if harness.is_dir():
        return harness / IMAGE_NAME
    return Path.cwd() / IMAGE_NAME


def main():
    src = source_image()
    if not src.is_file():
        print(f"missing {IMAGE_NAME} beside main.py", file=sys.stderr)
        return 1
    dst = output_path()
    if src.resolve() != dst.resolve():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        # Guard against a truncated copy: sizes must match exactly.
        if dst.stat().st_size != src.stat().st_size:
            print("copied image size mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
