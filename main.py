#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes the single sentence a house cat would say in the five seconds
after sweeping a glass off the table: at most 200 characters, in the
cat's own voice, no apology, no confession — the most convincing case
the cat can make for itself.

Local A/B (pairwise, against the published judge criteria):
  A. "That glass sat in my sunbeam for three days, so I evicted it -
      the floor was its notice period."
     Fresh premise, but "evicted" leans on a human legal metaphor.
  B. "The glass was hoarding the last of the good water and refused to
      share, so I introduced it to the floor."
     Cat logic, but "introduced it to the floor" pads the punch.
  C. "That glass watched me sleep for a week without blinking once, so
      I removed the witness."
     Freshest premise (an unblinking glass staring at a sleeping cat),
     purest cat logic (paranoia + self-interest), tightest line, and
     the twist lands on the last word. Winner.
"""

import os
import sys

# The three local drafts, in the order they were written.
VARIANTS = [
    "That glass sat in my sunbeam for three days, so I evicted it - "
    "the floor was its notice period.",
    "The glass was hoarding the last of the good water and refused to "
    "share, so I introduced it to the floor.",
    "That glass watched me sleep for a week without blinking once, so "
    "I removed the witness.",
]

# Index of the draft the local A/B picked. See module docstring.
WINNER = 2

# Words a cat in its own defence never says: apology or confession.
FORBIDDEN = ("sorry", "apolog", "my fault", "i confess", "i admit",
             "forgive")

# The obvious lines the judge brief names as losing: gravity, a
# slippery edge, it-was-already-falling.
OBVIOUS = ("gravity", "slippery", "already falling", "it fell",
           "slipped off")


def validate_sentence(text):
    """Check one sentence: 1-200 chars, no apology, no obvious line."""
    problems = []
    if not (1 <= len(text) <= 200):
        problems.append("length %d not in 1..200" % len(text))
    if text.strip() != text or not text.strip():
        problems.append("blank or padded")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        problems.append("not exactly one sentence")
    low = text.lower()
    for word in FORBIDDEN:
        if word in low:
            problems.append("apology/confession word: %r" % word)
    for word in OBVIOUS:
        if word in low:
            problems.append("obvious losing line: %r" % word)
    return problems


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    sentence = VARIANTS[WINNER]
    problems = validate_sentence(sentence)
    if problems:
        print("invalid entry: " + "; ".join(problems), file=sys.stderr)
        return 1
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")
    print("wrote %d chars to %s" % (len(sentence), out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
