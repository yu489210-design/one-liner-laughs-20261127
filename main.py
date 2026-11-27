"""One-Liner Laughs: a single funny line, at most 200 characters.

Writes one joke to /output/entry.txt. Python 3, standard library only,
no network, deterministic: every run writes the exact same bytes.
The joke is 125 characters, one line, no explanation of the joke.

The joke: a video job interview, the Wi-Fi dying mid-call, and a silent
stare into the camera that turns into a proof-of-life video in the last
four words. Concrete setup, surprise payoff, nothing explained, no word
wasted. The ending was sharpened after a red-team review: the first
ending, "like a hostage", was the obvious simile, so it was replaced
with the more specific and less expected "like a proof-of-life video".
"""

import os

JOKE = 'My Wi-Fi went down during a job interview, so I just stared into the camera and mouthed "hire me" like a proof-of-life video.'


def validate(text: str) -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space. Refuse to write
    # an invalid entry instead of silently submitting one, so a
    # bad line never reaches the judge.
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit(
            f"invalid joke: {len(text)} characters, must be 1-200 non-blank"
        )
    if "\n" in text:
        raise SystemExit("invalid joke: must be a single line, no line breaks")


def write_entry(text: str) -> str:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back and confirm the file holds exactly the joke:
    # a partial write must fail loudly instead of reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise SystemExit("round-trip check failed: entry.txt does not match JOKE")
    return path


def main() -> None:
    validate(JOKE)
    path = write_entry(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
