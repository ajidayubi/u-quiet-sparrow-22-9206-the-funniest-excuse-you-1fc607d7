"""Oversleeping-excuse entry: one line, written to /output/entry.txt.

Gate (sealed scorer): UTF-8 text of 1 to 120 characters, not only
white space. The line is fixed, so every run is deterministic.
"""
import os

LINE = (
    "I woke up, saw it was raining inside my dream, "
    "and stayed to help my dream-self find an umbrella."
)
MAX_CHARS = 120


def main():
    # Gate check: single line, non-blank, within the character cap.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
