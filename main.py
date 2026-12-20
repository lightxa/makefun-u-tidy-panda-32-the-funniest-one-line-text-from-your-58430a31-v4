"""The funniest text from your alarm clock after the fifth snooze.

Candidates considered:
1. A clock resigning in protest, neat but abstract.
2. A clock naming the cold floor, relatable but plain.
3. A clock contrasting the warm blanket and arctic floor, then
   revealing the 9am meeting started without your pants on.

Judge reasoning: the third line stacks two physical details and
a deadline, then lands an embarrassing image. It reads like a
text sent by something that has watched this happen before.
"""

import os
from pathlib import Path


LINE = (
    "fifth snooze? bold. the blanket is warm, the floor is arctic, "
    "and your 9am meeting just started without your pants on"
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) < 140
    assert "fifth snooze" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
