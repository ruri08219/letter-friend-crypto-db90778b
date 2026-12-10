"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to /output/entry.txt. The letter names how
the mistake feels (FOMO buy at the peak, red morning after), passes on one
honest lesson (if everyone is already celebrating, the party is over - ask
who is selling to you), and ends with encouragement and something to hold
on to (call me first next time).

The program self-validates the competition gate before writing: the text
must be UTF-8, 1 to 700 characters, and not only whitespace. If the gate
fails it refuses to write, so a bad letter can never be submitted.
"""

import os
import sys

LETTER = (
    "Hey. I know how it feels - the group chat going wild, green screenshots "
    "everywhere, and you thinking, if I don't buy now I'll miss it forever. "
    "Then morning comes and it's red, and the money's just... gone.\n\n"
    "Here's the one thing I learned the hard way: if everyone is already "
    "celebrating, the party is over. The people who made money got in "
    "before the screenshots, not after.\n\n"
    "Your $200 isn't proof you're dumb. It's tuition. Next time, before you "
    "tap buy, ask yourself who is selling to you - and why they're so happy "
    "to. Call me first next time. We'll check together. - Me"
)

MIN_CHARS = 1
MAX_CHARS = 700


def main():
    text = LETTER
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-700 chars,
    # not only whitespace.
    text.encode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"gate failed: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate failed: text is only whitespace", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
