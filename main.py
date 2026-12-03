"""Late Line, Big Laugh - a make.fun entry.

The program writes one line to /output/entry.txt: the funniest excuse
for being late to work. The gate allows 1 to 140 characters of UTF-8
text.

The excuse is a straight-faced, believable one-liner with a modern
twist: a sleep tracker gave a near-perfect score, so staying in bed
became the rational choice - protecting the streak mattered more than
the morning standup. It is on subject (late for work), fresh (no
alarm-clock or traffic cliche), and tight enough to land in one read.
"""

import os

LINE = "My sleep score hit 94, so I stayed in bed to protect the streak."


def write_entry() -> str:
    """Write LINE to entry.txt and return the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    # The gate only judges lines of 1 to 140 characters; fail loudly
    # here rather than silently submitting an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate wants 1-140"
    # The gate reads one text: a newline inside the line would split it,
    # so refuse one here rather than submitting a broken entry.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    path = write_entry()
    # Read the file back and verify the gate sees exactly what we wrote:
    # one line, UTF-8, non-blank, within the 140-character limit, and the
    # same number of bytes as the line encodes to.
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    assert saved == LINE, "entry.txt content differs from LINE"
    assert saved.strip(), "entry.txt must not be only whitespace"
    assert len(saved.encode("utf-8")) == len(LINE.encode("utf-8")), "byte length mismatch"
    print(f"wrote {len(LINE)} chars to {path} (verified read-back)")
    print(LINE)


if __name__ == "__main__":
    main()
