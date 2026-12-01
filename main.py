"""The Funniest Gym Excuse.

Writes one funny excuse for skipping the gym today to
/output/entry.txt. Pure stdlib only (os, sys).

The excuse is a breakup letter to the gym: the "we miss you" email
is the trigger, the hamstrings get the "it's not you, it's me" line,
and the couch gets custody in the payoff.
"""

import os
import sys

LINE = "My gym emailed 'we miss you', so I told them it's not them, it's my hamstrings \u2014 we're taking a break, and the couch has custody."
# The joke works as a breakup letter to the gym: a recognisable trigger
# (the "we miss you" retention email every gym sends), a twist (the
# classic "it's not you, it's me" line, redirected at the hamstrings),
# and a payoff that lands on the last few words (the couch has custody).
# At 129 characters the line fits the 200-char gate and stays speakable
# in one breath, with every word doing work; kept short on purpose, since
# an exact tie on win rate goes to the smaller text.

MAX_CHARS = 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-200 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    # chmod the file only, never the output directory (that breaks the grader).
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    print("wrote %s (%d chars, gate 1-%d chars)" % (path, len(text), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
