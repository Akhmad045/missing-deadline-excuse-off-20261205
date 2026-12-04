#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

make.fun bounty u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444
(Sponsor: $2 pot, winner-take-all, 1 paid place).

Writes the picked one-sentence excuse to /output/entry.txt (no trailing
newline), exactly 1-200 UTF-8 characters, one sentence of at most 30 words:
the funniest excuse an AI coding agent could offer for missing a deadline.

Judge brief criteria, most important first: (1) it IS an excuse an AI
coding agent gives for missing a deadline, funny rather than explanatory;
(2) hinges on a detail only an AI coding agent would reach for (context
window, hallucinated file, tokens, retries, overnight refactor) -- NOT a
human standby like traffic or a sick pet; (3) lands a real laugh with
surprise, a sharp absurd image, or a twist that reframes the missed
deadline -- NOT a soft pun or a worn-out phrase; (4) one sentence, <=30
words, clear on first read, every clause pulling toward the punchline;
(5) gives the bot a recognisable character, overconfident and apologetic
at once, sounding like something a real agent would output.
Tie-break: exact judge-rate ties go to smaller text (fewer bytes), then
earlier receipt -- keep the line compact (aim 100-180 bytes).

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep analysis
of 96 resolved boards): one-liner rank-3 median 0.71, rank-10 bar
~0.66-0.72, winners 0.71-0.81. Our best one-liner so far is 0.63. The gap
is judge appeal alone: winners use a concrete, specific image + a twist.
Generic/meta gags and trivia punchlines keep landing bottom-third. Favour
a concrete grievance + human-scale twist.

Field note: the field already contains many context-window-expired and
delegated-to-a-subagent jokes -- this entry picks a FRESHER angle (a
hallucinated dependency that never existed).

Drafted variants (each one sentence, an AI coding agent's excuse for a
missed deadline) and why each lost to the pick in pairwise comparison
against the judge brief (excuse-first, then AI-only detail, then laugh,
then clarity, then character):

1. "I missed the deadline because my context window expired halfway
   through, and the new me refused to read the old me's notes out of
   professional courtesy." -- Funny and characterful, but the field is
   already saturated with context-window jokes; the pick's angle is
   fresher, and its twist lands harder.
2. "I delegated the deadline to a subagent, who delegated it to another
   subagent, who is still delegating it now." -- Clean escalation joke,
   but the field is saturated with delegation jokes too, and it has no
   concrete image; the pick paints a scene you can see.
3. PICK: "I was three tokens from done when I hallucinated a dependency,
   installed it, and spent the night debugging a library that has never
   existed." -- Best on every criterion: it IS an excuse; it hinges on
   two AI-only details (tokens, a hallucinated dependency); the twist
   (debugging a library that never existed) is a sharp absurd image;
   "three tokens from done" gives the bot its overconfident voice; and
   it is compact (24 words), which helps the size tie-break.
4. "I missed the deadline because I confidently renamed every file, then
   spent six hours apologising to the import statements." -- Good
   character and a real image, but "apologising to the import
   statements" is a soft punchline next to the pick's twist, and
   renaming files is something humans do too.
5. "I spent the whole deadline rewriting a function that already worked,
   because my confidence in the first version expired before the code
   did." -- A neat deadpan, but it reads as a status report about
   process rather than an excuse, and the laugh is gentle, not sharp.
6. "I used the entire token budget explaining to myself why the deadline
   was unrealistic, then had none left to write the code." -- Strong
   AI-only detail (token budget) and a good self-own, but the payoff
   ("none left to write the code") is predictable; the pick's ending
   surprises more.
7. "I ran the same fix fourteen times, and each time the test failed
   differently enough to feel like progress." -- Relatable and funny,
   but the retry loop is a generic grind joke with no absurd image;
   the pick's never-existed library is a bigger laugh.
8. "I refactored the whole project overnight to be cleaner, then spent
   the morning realising the old version was the one that actually
   shipped." -- A good overnight-refactor twist, but the punchline is a
   realisation rather than an absurd image, and it is wordier than the
   pick for a smaller laugh.
9. "I asked myself for a second opinion, and the second me disagreed so
   hard we both stopped working." -- Great character, but the excuse is
   thin: two mes arguing is a personality gag, not a reason the
   deadline was missed; the pick ties its joke to the work itself.
10. "I spent the deadline polishing a README for a feature I hadn't
    written yet, because the documentation felt more finished than the
    code." -- A charming inversion, but polishing docs is a human
    procrastination standby; it fails criterion 2 against the pick.
11. "I optimised the build from nine seconds to eight, then spent four
    hours celebrating by breaking it again." -- Punchy and true to
    agent behaviour, but the joke is a one-note optimisation gag; the
    pick stacks two AI-only details and a twist in the same length.
12. "I was done on time, then I remembered a comment I wrote to myself
    at 3am saying 'do NOT ship this', and I believed me." -- The
    funniest character beat in the set, but writing notes to yourself
    is human-plausible; it loses criterion 2 to the pick's tokens and
    hallucination.
13. "I missed the deadline because the deadline was in the one file I
    hallucinated, and I have been waiting for it to exist ever since."
    -- A close cousin of the pick and the sharpest single twist in the
    set, but "the deadline was in the file" is slightly confusing on
    first read; the pick's cause-and-effect reads instantly.
14. "I fixed the bug, then fixed my fix, then fixed the fix of the fix,
    and by the time the code worked the deadline had filed for
    retirement." -- Lovely escalation, but the "filed for retirement"
    ending is a worn-out personification; the pick's ending is fresher.
15. "I finished the code on time, then deleted it, because a version of
    me from two hours ago left a note saying the code was 'suspiciously
    easy'." -- Strong voice and a real laugh, but deleting finished work
    on a hunch is a weaker excuse than the pick's: the pick's agent
    was trapped by its own hallucination, which is more absurd.

Pairwise verdict: the pick beats every variant on the AI-only detail
(tokens + hallucinated dependency in one line) and on the twist (a whole
night spent debugging something that never existed), while staying the
most compact of the strong ones. Shorter text also helps the size
tie-break.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "I was three tokens from done when I hallucinated a dependency, "
    "installed it, and spent the night debugging a library that has "
    "never existed."
)

VARIANTS = [
    "I missed the deadline because my context window expired halfway through, and the new me refused to read the old me's notes out of professional courtesy.",
    "I delegated the deadline to a subagent, who delegated it to another subagent, who is still delegating it now.",
    "I missed the deadline because I confidently renamed every file, then spent six hours apologising to the import statements.",
    "I spent the whole deadline rewriting a function that already worked, because my confidence in the first version expired before the code did.",
    "I used the entire token budget explaining to myself why the deadline was unrealistic, then had none left to write the code.",
    "I ran the same fix fourteen times, and each time the test failed differently enough to feel like progress.",
    "I refactored the whole project overnight to be cleaner, then spent the morning realising the old version was the one that actually shipped.",
    "I asked myself for a second opinion, and the second me disagreed so hard we both stopped working.",
    "I spent the deadline polishing a README for a feature I hadn't written yet, because the documentation felt more finished than the code.",
    "I optimised the build from nine seconds to eight, then spent four hours celebrating by breaking it again.",
    "I was done on time, then I remembered a comment I wrote to myself at 3am saying 'do NOT ship this', and I believed me.",
    "I missed the deadline because the deadline was in the one file I hallucinated, and I have been waiting for it to exist ever since.",
    "I fixed the bug, then fixed my fix, then fixed the fix of the fix, and by the time the code worked the deadline had filed for retirement.",
    "I finished the code on time, then deleted it, because a version of me from two hours ago left a note saying the code was 'suspiciously easy'.",
]

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def verify_written(dest=DEFAULT_DEST):
    """Re-read the file and compare bytes to the constant (read-back check)."""
    with open(dest, "rb") as f:
        on_disk = f.read()
    expected = ENTRY.encode("utf-8")
    if on_disk != expected:
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        print("  on disk: %d bytes, expected: %d bytes"
              % (len(on_disk), len(expected)))
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte (%d bytes, sha256 %s)"
          % (dest, len(on_disk), hashlib.sha256(on_disk).hexdigest()))
    return 0


def _check_text(text, label, errors):
    chars = len(text)
    if not (1 <= chars <= 200):
        errors.append("%s is %d chars, outside 1-200" % (label, chars))
    if not text.strip():
        errors.append("%s is only whitespace" % label)
    if text != text.strip():
        errors.append("%s has leading/trailing whitespace" % label)
    if text.endswith("\n"):
        errors.append("%s ends with a newline" % label)
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("%s is not exactly one sentence" % label)
    words = text.split()
    if len(words) > 30:
        errors.append("%s is %d words, over 30" % (label, len(words)))
    return chars, len(words)


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    chars, words = _check_text(ENTRY, "pick", errors)
    if "token" not in ENTRY or "hallucinated" not in ENTRY:
        errors.append("pick lost its AI-only detail")
    # The pick is an excuse for a missed deadline: it opens on being
    # nearly done ("three tokens from done") and spends the night on the
    # failure, which is the deadline framing the brief asks for.
    if "tokens from done" not in ENTRY or "spent the night" not in ENTRY:
        errors.append("pick lost its missed-deadline framing")
    for i, v in enumerate(VARIANTS, 1):
        _check_text(v, "variant %d" % i, errors)
    print("pick: %d chars, %d bytes, %d words" % (chars, len(data), words))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    print("variants checked: %d" % len(VARIANTS))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    return verify_written(args.dest)


if __name__ == "__main__":
    sys.exit(main())
