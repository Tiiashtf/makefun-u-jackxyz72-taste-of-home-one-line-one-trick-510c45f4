#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — writes the entry line to entry.txt."""

import os
import shutil
import sys
from pathlib import Path

LINE = (
    "Mum's nasi goreng: fry the sambal in chicken fat till it turns "
    "brick-red and the whole house sneezes, then toss in cold rice "
    "— smoky, glossy, sweet at the edges, gone before the plates cool."
)


def clear_contents(directory: Path) -> None:
    """Remove everything inside directory, never the directory itself."""
    for child in directory.iterdir():
        if child.is_symlink() or not child.is_dir():
            child.unlink()
        else:
            shutil.rmtree(child)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    clear_contents(out_dir)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != LINE:
        print("entry.txt read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200 or not written.strip():
        print("entry.txt outside the 1-200 character gate", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("entry.txt must stay a single line", file=sys.stderr)
        return 1
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
