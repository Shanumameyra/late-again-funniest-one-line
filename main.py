"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one line (84 characters) to /output/entry.txt: the excuse for
being late to work — stuck behind a funeral procession for a goldfish,
too polite to overtake it.

Why this line: a premise the rest of the field will not use (a goldfish
funeral, not an alarm, traffic, or a dog), deadpan (politeness as the
reason for being late), and funny in the words themselves with no setup
and no follow-up needed — it reads like something a person would
actually say to a boss while stretching the truth as far as it goes.

Deterministic and offline: no input, no network, no randomness — the
same line every run. Kept short on purpose: on an exact Judge win-rate
tie the smaller text (fewer bytes) places first.
"""

import os

# The entry: one line, one sentence, no hashtag, no stage direction.
LINE = "I was stuck behind a funeral procession for a goldfish and it felt rude to overtake."

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry line exactly, with no trailing newline."""
    text = LINE
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
