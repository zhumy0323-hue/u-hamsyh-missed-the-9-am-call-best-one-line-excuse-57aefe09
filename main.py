#!/usr/bin/env python3
"""Write a single-line excuse for missing the 9 AM call.

The line is deliberately concrete in its first half (notes open,
coffee poured, a specific minute) so it feels lived-in rather than
invented, then turns on a physical image: locked in the bathroom
holding the doorknob while the phone buzzes on the desk. That also
explains the silence. No alarm clock, no traffic, no follow-up.
"""

import os
from pathlib import Path

EXCUSE = (
    "I had my notes open and coffee poured at 8:57, then spent the "
    "call locked in my bathroom holding the doorknob while my "
    "phone buzzed on my desk."
)


def validate(line: str) -> str:
    """Return the line if it meets the brief, otherwise raise."""
    if not line or line != line.strip():
        raise ValueError("excuse must be non-empty with no outer padding")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 120 <= len(line) <= 160:
        raise ValueError(f"excuse length {len(line)} outside 120-160 chars")
    lowered = line.lower()
    for tired in ("alarm", "traffic", "overslept", "snooze"):
        if tired in lowered:
            raise ValueError(f"excuse uses a banned cliche: {tired}")
    if not line.endswith("."):
        raise ValueError("excuse must end with a full stop")
    return line


def main() -> None:
    line = validate(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(output_dir) / "entry.txt" if output_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} chars to {target}: {line}")


if __name__ == "__main__":
    main()
