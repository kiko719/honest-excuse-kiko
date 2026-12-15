#!/usr/bin/env python3
"""The Honest Excuse - one-line entry for make.fun."""

import os
from pathlib import Path

LINE = (
    "Sorry, I spent Tuesday in meetings about this deadline, Wednesday "
    "rescuing everyone else's, and Thursday discovering the final "
    "numbers were still in someone else's inbox."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"line length {len(LINE)} outside 1-280")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    LINE.encode("ascii")  # raises if non-ASCII

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="ascii")

    read_back = output_path.read_text(encoding="ascii")
    if read_back != LINE:
        raise ValueError("read-back mismatch")
    if read_back.endswith("\n"):
        raise ValueError("trailing newline found")


if __name__ == "__main__":
    main()
