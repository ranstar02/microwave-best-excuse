#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes one line -- the excuse a microwave gives when it stops heating
the food but keeps spinning -- to /output/entry.txt.

Deterministic, no network, no environment secrets, no dynamic imports.
"""

import os
from pathlib import Path

LINE = (
    "I spun your dinner for three minutes and beeped like I meant it "
    "— the heating element called in sick, and I don't do cover shifts."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    output_path.write_text(text + "\n", encoding="utf-8")

    # Read-back check: what we wrote is exactly what we meant to write.
    written = output_path.read_text(encoding="utf-8").strip()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not match LINE")

    print(text)
    print(f"({len(text)} characters -> {output_path})")


if __name__ == "__main__":
    main()
