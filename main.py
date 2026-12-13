"""Write a one-line product review of being human to entry.txt."""

import re
from pathlib import Path

ENTRY = "Teeth rot, knees predict rain, and robots still doubt I am human: 2 stars."
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    if not re.search(r"\b[1-5] stars?\.$", text):
        raise ValueError("entry must close with a star rating of one to five stars")
    if len(re.findall(r"[.!?]", text)) != 1:
        raise ValueError("entry must be a single sentence")


def main() -> None:
    validate(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
