"""One Sentence to Grow AgentQuest — one growth idea, written to /output/entry.txt.

The idea is a streak badge with teeth: a badge is minted only after seven
straight daily check-ins, and every further seven-day streak kept alive mints
another one. A single missed day breaks the streak, and the badge that streak
was building toward is gone for good — so the fear of losing a badge pulls
people back every day, and every kept streak mints one more.
"""

from pathlib import Path

ENTRY = (
    "Mint a badge only after seven straight daily check-ins, then mint another "
    "for every seven-day streak kept alive, so a single missed day breaks the "
    "streak and the badge it was building toward is gone for good."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text):
    """The sealed scorer wants UTF-8 text of 1 to 240 characters, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 240:
        raise ValueError("entry must be at most 240 characters")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("entry.txt did not round-trip byte-identical")
    if len(written) > 240:
        raise ValueError("entry.txt is over the 240-character gate")
    print(f"{len(written)} chars: {written}")


if __name__ == "__main__":
    main()
