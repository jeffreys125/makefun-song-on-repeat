"""Entry for 'The Song on Repeat in Your Headphones the Longest'.

Writes one line (song title plus the detail that makes it mine) to
/output/entry.txt, UTF-8, 1-200 characters.
"""

import os
from pathlib import Path

LINE = (
    "\"Midnight City\" by M83 — for the saxophone at 3:04, when my commute "
    "turns into closing credits of a film where I got the girl, the job, "
    "and the last train home."
)


def main() -> int:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
