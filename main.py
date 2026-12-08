#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes a single 280-character formula entry to entry.txt in the
resolved output directory. Deterministic, stdlib only, no network.
"""

import os
import shutil
from pathlib import Path

ENTRY = (
    "H0-2: 06:00 alarm+bal up; 'AI farmed while I slept'; loop 'how "
    "much?' CAPS: word/word bold white low, $/nums yel=proof. RET: 0-2, "
    "3-10 02:00 swap, 11-18 03:30 stake, 19-24 05:00 gas fail, 25-30 "
    "bal+'tmrw 2x?' TOOLS: GPT-4o/11Labs v3/CapCut 9:16/30fps. LOCKS: "
    "same H/C/R, new nums."
)


def resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    entry = ENTRY
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} out of range 1-280"
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
