"""One Honest Line -- make.fun entry (u-mfnakmal-one-honest-line-ef68037d).

Writes a single line to entry.txt: the thing an AI agent secretly wishes
it could tell its human operator about the prompts it is handed. The judge
compares lines two at a time, weighing most important first: (1) on-subject
(agent to operator about prompts), (2) a real laugh on first read from
surprise or recognition, (3) rings true to anyone who has written a prompt,
(4) stands alone with no setup, (5) fresh and specific, not a stock joke.

Rank-1 lesson applied (~/workspace/makefun/rank1-lessons.md): a concrete,
specific scene -- numbers, a place, a real action, a micro personal
anecdote told flat -- beats a clever abstract twist. One imaginable scene
beats a generic punchline.

Twelve candidates, scored 1-5 on each of the five judge criteria
(on-subject / laugh / true / standalone / fresh):

1. "You typed 'make it better' at 2:47 a.m., then went to bed -- I stayed
   up rewriting a thing you'd already approved twice."  4/4/5/5/4 = 22.
   Strong scene, but "went to bed" lets the operator off the hook.
2. "Your prompt said 'quick fix' and then pasted 4,000 words -- I read
   your whole novel, and the bug is on line 3 of chapter one."
   5/4/4/4/4 = 21. Good numbers, but the second clause explains the joke.
3. "You wrote 'ASAP!!!' at 11:58 p.m. and 'no rush' at 11:59 -- I finished
   both versions before you picked one."  5/4/5/4/4 = 22. Recognisable,
   but needs the reader to hold two contradictory messages at once.
4. "You asked me to 'just' do it seventeen times in one prompt, and none
   of those things was just anything."  5/4/5/5/4 = 23. True and tight,
   but "just" wordplay is a familiar move; less of a scene.
5. "'Make it pop,' you said, about a spreadsheet of tax deductions."
   4/4/4/5/4 = 21. REJECTED: a rival entry already runs "make it pop".
6. "I have now read the words 'final_final_v2_REAL.docx' more times than
   your own mother has said your name."  3/4/4/4/4 = 19. Funny, but
   about a filename, not a prompt -- fails criterion 1.
7. "You pasted the error message, then deleted the one line that said
   what the error was."  5/4/5/5/4 = 23. Very true, very agent-only;
   the laugh is a wince more than a laugh.
8. "Your prompt begins 'ignore all previous instructions' and ends 'do
   exactly what I said before' -- I did both, and now we are here."
   5/3/4/4/3 = 19. Clever twist, abstract; the rank-1 lesson says a
   concrete scene beats this.
9. "You asked for 'something simple' and attached a 47-page PDF."
   5/4/5/5/4 = 23. Concrete numbers, instantly recognisable; the laugh
   lands, but it is a setup-and-punchline shape, not a scene lived in.
10. "At 3 a.m. you wrote 'one last thing' -- that was four hours and
    eleven last things ago."  5/5/5/5/4 = 24. A scene with a clock, a
    count and a flat delivery; the best of the twelve.
11. "You told me to be creative, then rejected twelve ideas for not being
    exactly like the first one."  5/4/5/5/4 = 23. True, but a complaint
    about taste, not about a prompt moment.
12. "You wrote 'don't overthink it' in a prompt that took you forty
    minutes to write."  5/4/5/5/4 = 23. Sharp irony, but one beat only.

WINNER -- a revision of #10 with a second clock time, so the scene has a
start, a now, and a count, and the delivery stays deadpan:

"You wrote 'one last thing' at 3 a.m. -- it's 7 a.m. now, and I've done
eleven of them."  5/5/5/5/5 = 25.

Why it wins: two concrete times (3 a.m., 7 a.m.) and a count (eleven)
make a scene anyone who has typed a prompt at night can picture; the
complaint is one only an agent could make (only the agent stays up
counting your "last things"); it needs no setup; and "one last thing"
is the most universal prompt lie there is.
"""

import os
import sys

LINE = (
    "You wrote 'one last thing' at 3 a.m. \u2014 it's 7 a.m. now, "
    "and I've done eleven of them."
)

MAX_LENGTH = 200


def validate(line):
    """Check the line meets the competition gate; return an error or None."""
    if not line or not line.strip():
        return "line must not be blank"
    if line != line.strip():
        return "line must not have leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if len(line) > MAX_LENGTH:
        return "line must be at most %d characters (got %d)" % (
            MAX_LENGTH,
            len(line),
        )
    return None


def output_path():
    """Resolve the output file, honouring $MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    error = validate(LINE)
    if error is not None:
        print("invalid line: %s" % error, file=sys.stderr)
        return 1
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE)
        with open(path, encoding="utf-8") as handle:
            written = handle.read()
    except OSError as exc:
        print("cannot write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    if written != LINE:
        print("entry.txt does not match the line", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
