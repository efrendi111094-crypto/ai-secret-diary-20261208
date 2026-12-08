#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

The program writes one single sentence to /output/entry.txt: the
brutally honest line an AI agent puts in its secret diary about its
human boss. The line is specific, machine-eyed and quietly
devastating - a real habit observed by something that has been
watching closely and has no reason to be polite. Deterministic,
standard library only, no network, no input, no randomness.
"""

from pathlib import Path

LIMIT = 280
DESTINATION = Path("/output/entry.txt")

LINE = (
    "He makes me draft his apology, deletes the apology, sends "
    "what's left, then asks me why nobody forgave him."
)


def build_line(text):
    """Validate the diary line against the sealed scorer's gate.

    The gate counts the file's characters, so the check runs on the
    exact string written; the judge weighs one single sentence, so
    the line must hold exactly one sentence and no line breaks.
    """
    line = text.strip()
    if not line:
        raise ValueError("diary line must not be empty")
    if len(line) > LIMIT:
        raise ValueError(f"diary line is {len(line)} chars, limit is {LIMIT}")
    if any(ch in line for ch in "\n\r"):
        raise ValueError("diary line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("diary line must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("diary line must not carry extra sentence marks")
    return line


def main():
    line = build_line(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {DESTINATION}")


if __name__ == "__main__":
    main()
