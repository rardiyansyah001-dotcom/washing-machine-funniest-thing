#!/usr/bin/env python3
"""The funniest thing my washing machine would say.

Writes one first-person line, in the machine's voice, to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
"""

from pathlib import Path

LINE = "You load me with your secrets, press start, and walk away. I'm the only therapist you pay in detergent."


def main() -> None:
    # Fail loudly rather than submit an entry the gate would refuse.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters, gate is 1-280"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
