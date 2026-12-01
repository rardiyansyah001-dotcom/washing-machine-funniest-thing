#!/usr/bin/env python3
"""Washing machine one-liner v2: writes the entry line to /output/entry.txt."""

import os

LINE = "I ate your AirPods, your loyalty card, and one sock. The sock was an accident. The rest was rent."

def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 chars"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
