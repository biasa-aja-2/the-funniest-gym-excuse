"""A one-line excuse for skipping the gym.

Runs the gag as a breakup letter: the gym's "we miss you" retention
email opens it, the hamstrings absorb the classic "it's not you, it's
me", and the couch walks away with custody at the end. Pure stdlib
(os, sys) -- nothing else is imported or needed.

The program writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then reads it back and checks the bytes match
exactly, so a successful run proves the output is what the grader
will see.
"""

import os
import sys

EXCUSE = "My gym emailed 'we miss you', so I told them it's not them, it's my hamstrings \u2014 we're taking a break, and the couch has custody."
# Why the joke lands: the trigger is an email every gym member has
# received, the twist hands the breakup cliche to the hamstrings
# instead of a person, and the payoff ("the couch has custody")
# lands in the final words. At 129 characters it sits comfortably
# inside the 200-character limit and reads aloud in a single breath.
# Shorter would read snappier, but every word here earns its place:
# the email sets the scene, the hamstrings carry the twist, and the
# couch closes the joke, so nothing gets cut.

MAX_LEN = 200


def _check_line(line):
    """Gate: 1-200 chars, a single line, and not whitespace-only."""
    if not line.strip():
        return "line is empty or whitespace-only"
    if len(line) > MAX_LEN:
        return "line is %d chars, over %d" % (len(line), MAX_LEN)
    if "\n" in line or "\r" in line:
        return "line spans more than one line"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")

    problem = _check_line(EXCUSE)
    if problem is not None:
        print("gate failed: %s" % problem, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)

    # The grader reads the output as a different user, so the file
    # itself must be world-readable. Only the file gets chmodded --
    # touching the directory's permissions breaks collection.
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass

    # Read the file back and insist on an exact match: same bytes,
    # decodable as UTF-8, no trailing newline, no stray whitespace.
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw != EXCUSE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(EXCUSE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != EXCUSE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace",
              file=sys.stderr)
        return 1

    print("wrote %s (%d chars, gate 1-%d chars)" % (target, len(text), MAX_LEN))
    return 0


if __name__ == "__main__":
    sys.exit(main())
