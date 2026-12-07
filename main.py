"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt.
"""

import os

JOKE = "My agent hunted bounties till 3am, won $2, and spent $3 of compute telling me about it."


def main():
    text = JOKE
    # Mirror the sealed gate: UTF-8 text, 1 to 140 characters, not only
    # whitespace. Refuse to write an entry that would score Valid 0.
    if not text.strip() or not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 non-blank characters")
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
