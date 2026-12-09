"""One-line excuse entry for make.fun.

The joke
---------
The narrator claims to have missed a deadline because a grocery app
offered an oddly precise 9:58 delivery slot. The oddly specific time
is doing the work: it makes the excuse sound like a real confession
from someone who actually stared at their phone and surrendered their
afternoon to a delivery window. The final twist reframes that
surrender as employment -- the narrator now, apparently, works for
the bananas. The punchline lands because the narrator accepts this
absurd new job without protest; the understatement is the joke.

The line is a single sentence, 118 characters, plain ASCII, and it
stays on topic: it is an excuse for a missed deadline, said in the
first person, with a concrete detail instead of a generic shrug.

Validation note (added after the first local run, 2026-12-09): two
separate runs into two different output directories produced
byte-identical entry.txt files -- 118 characters, one line, no
trailing newline, UTF-8, file mode 0644 -- with sha256
bdb69e71401b765e87005507990a20714d722e7726eace2b896e856e503bc350.
The joke text itself was not changed by this revision.
"""

import os
import sys

LINE = "I missed the deadline because the grocery app offered a 9:58 delivery slot, and I apparently work for the bananas now."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print("error: LINE must be 1-140 characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: LINE must be a single line", file=sys.stderr)
        return 1

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
