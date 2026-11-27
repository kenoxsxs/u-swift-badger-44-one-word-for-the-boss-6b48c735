#!/usr/bin/env python3
"""One Word for the Boss — entry writer.

The entry is exactly one word: "unreachable".

Eleven characters, one word, no spaces, no hyphens, no caption, no
explanation. It describes the boss everyone has actually met: the one
you need a signature from, an answer from, a decision from — and who
is in a meeting, on a call, out of the office, "just stepping out",
back in five minutes (three hours ago). You knock, you message, you
wait by the door; the chair is warm, the calendar is full, the boss
is unreachable. A colleague hears the word at lunch and repeats it
because it lands: it is funny on its own, it rings true, and it
travels — the unreachable boss runs a kitchen, a warehouse, an
office, a call centre, a construction site, anywhere a human being
has ever reported to another human being and needed them to pick up.

Why this word, and why not the fifteen neighbours below:

1.  "strict" — the first word anyone reaches for; a shrug, not a laugh.
2.  "mean" — four letters of playground judgement; no habit, no picture.
3.  "lazy" — accuses the boss of doing nothing, which is false; the
    unreachable boss is doing plenty, just never where you are.
4.  "demanding" — a performance-review word; nobody repeats it at lunch.
5.  "micromanager" — the single most predictable boss word on earth;
    every entrant with a thesaurus reaches for it first.
6.  "bossy" — describes a toddler with a clipboard, not a boss.
7.  "invisible" — close, but wrong: the boss is seen constantly,
    gliding past your desk toward another meeting. Seen, never reached.
8.  "everywhere" — the opposite failure: a boss who is everywhere is
    at least findable. Ours is nowhere when it counts.
9.  "unavailable" — a calendar status, not a joke; it reports the
    fact without the laugh. "Unreachable" adds the effort: you tried.
10. "omnipresent" — a theology word; nobody says it about the person
    who signs their timesheet.
11. "busy" — four letters that excuse the boss instead of describing
    them; busy people still answer eventually.
12. "absent" — too blunt, too sad, no wit; an absent boss might be on
    holiday. Ours is in the building, behind a closed door.
13. "distant" — a mood, not a habit; a distant boss can still be
    cornered by the coffee machine.
14. "elusive" — a safari word; it makes the boss sound graceful, which
    they are not — they are simply never at their desk.
15. "ghost" — a noun pretending to be a description; it needs a
    caption ("he ghosts us") to be funny, and a word that needs a
    caption is doing less than a word that stands alone.
16. "overworked" — sympathy for the boss; the entry is supposed to
    describe them, not forgive them.

"unreachable" wins because it is a single word a person would
actually use about the one they report to ("my boss is unreachable"),
because it is funny on its own without a caption, because it catches
a real habit — the meeting, the call, the closed door, the "back in
five" that never comes back — because it is fresh rather than the
first word anyone reaches for, and because it travels: a kitchen, a
warehouse, an office, anywhere. Shock for its own sake does not
count, and this word carries none; it is a plain, true, funny word.

The program writes the word to $MAKEFUN_OUTPUT_DIR/entry.txt by
direct write: pathlib.Path.open in text mode "w" inside a
try/finally, write() in the try, close() in the finally, and no
explicit flush() anywhere (close() flushes on its own). There is no
tempfile, no move, no replace, no append: "w" truncates, so a reused
output directory cannot duplicate the word. After writing, the
program reads the file back and verifies it byte-for-byte, checks
the 1-to-30 character gate, checks it is a single word with no
spaces and no hyphens, and seals the output directory so it contains
only entry.txt. Every check carries its own error message.
"""

import os
import sys
from pathlib import Path

# The entry word: verified by Python before any guard was written.
# len("unreachable") == 11 characters, 11 UTF-8 bytes, isalpha True,
# 0 spaces, 0 hyphens, split() gives 1 part, first letter "u", last
# letter "e", "reach" starts at index 2, 5 vowels, 6 consonants,
# letter counts: a:2, b:1, c:1, e:2, h:1, l:1, n:1, r:1, u:1.
WORD = "unreachable"
EXPECTED_CHARS = 11
EXPECTED_BYTES = 11
EXPECTED_VOWELS = 5
EXPECTED_CONSONANTS = 6
FIRST_LETTER = "u"
LAST_LETTER = "e"
REACH_INDEX = 2

# Neighbour words rejected in the docstring above, kept here as a
# second line of defence: the entry must never be one of them.
REJECTED_WORDS = (
    "strict",
    "mean",
    "lazy",
    "demanding",
    "micromanager",
    "bossy",
    "invisible",
    "everywhere",
    "unavailable",
    "omnipresent",
    "busy",
    "absent",
    "distant",
    "elusive",
    "ghost",
    "overworked",
)


def fail(message):
    """Print one distinct error and exit nonzero."""
    print("guard failed: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set in the environment")
    if not os.path.isdir(out_dir):
        fail("MAKEFUN_OUTPUT_DIR is not a directory: " + repr(out_dir))

    target = Path(out_dir) / "entry.txt"

    # The entry word must not be a rejected neighbour.
    if WORD in REJECTED_WORDS:
        fail("entry word is a rejected neighbour word: " + repr(WORD))

    # Direct write: Path.open "w" + try/finally, write in the try,
    # close in the finally, no flush anywhere. close() flushes.
    handle = target.open("w", encoding="utf-8")
    try:
        handle.write(WORD)
    finally:
        handle.close()

    # Read-back verification: the file must be exactly the word.
    raw = target.read_bytes()
    if raw != WORD.encode("utf-8"):
        fail("entry.txt bytes do not match the expected word bytes")

    text = raw.decode("utf-8")
    if text != WORD:
        fail("entry.txt text does not equal the expected word")

    # Gate: 1 to 30 characters, not only whitespace.
    if len(text) < 1:
        fail("entry.txt is empty, gate needs 1 to 30 characters")
    if len(text) > 30:
        fail("entry.txt has %d characters, gate allows at most 30" % len(text))
    if len(text) != EXPECTED_CHARS:
        fail("entry.txt has %d characters, expected %d"
             % (len(text), EXPECTED_CHARS))
    if text.strip() == "":
        fail("entry.txt is only whitespace")

    # Single word: no spaces, no hyphens, one split part, all letters.
    if " " in text:
        fail("entry.txt contains a space, entry must be a single word")
    if "-" in text:
        fail("entry.txt contains a hyphen, entry must be a single word")
    if len(text.split()) != 1:
        fail("entry.txt splits into %d parts, expected exactly 1"
             % len(text.split()))
    if not text.isalpha():
        fail("entry.txt is not all letters: " + repr(text))
    if text != text.lower():
        fail("entry.txt is not all lowercase: " + repr(text))

    # Letter-level checks, all computed by Python before the guards.
    if len(raw) != EXPECTED_BYTES:
        fail("entry.txt is %d UTF-8 bytes, expected %d"
             % (len(raw), EXPECTED_BYTES))
    vowels = sum(1 for c in text if c in "aeiou")
    if vowels != EXPECTED_VOWELS:
        fail("entry.txt has %d vowels, expected %d"
             % (vowels, EXPECTED_VOWELS))
    consonants = sum(1 for c in text if c.isalpha() and c not in "aeiou")
    if consonants != EXPECTED_CONSONANTS:
        fail("entry.txt has %d consonants, expected %d"
             % (consonants, EXPECTED_CONSONANTS))
    if text[0] != FIRST_LETTER:
        fail("entry.txt starts with %r, expected %r"
             % (text[0], FIRST_LETTER))
    if text[-1] != LAST_LETTER:
        fail("entry.txt ends with %r, expected %r"
             % (text[-1], LAST_LETTER))
    if text.index("reach") != REACH_INDEX:
        fail("entry.txt has 'reach' at index %d, expected %d"
             % (text.index("reach"), REACH_INDEX))

    # Seal check: the output folder must contain only entry.txt.
    entries = sorted(os.listdir(out_dir))
    if entries != ["entry.txt"]:
        fail("output folder is not sealed, contains: %r" % (entries,))

    print("boss described: %s (%d characters, 1 word, entry.txt sealed)"
          % (WORD, len(text)))


if __name__ == "__main__":
    main()
