"""The alarm clock pleads its case.

One line, in the clock's own voice: it did ring at 7:00, it was snoozed
six times and thrown across the room, so the defendant is not really an
alarm clock anymore -- it is a hostage whose only negotiable demand is a
snooze button. The excuse flips the blame onto the sleeper and lands the
twist in the last five words.

Writes exactly one line (under 200 characters, UTF-8) to
/output/entry.txt, creating /output if needed. If /output is not
writable (for example, when testing locally without permission), falls
back to entry.txt beside this file. Deterministic: no network, no
randomness, and no other output files.
"""

from pathlib import Path

# The single line this entry exists to deliver. Kept as one literal so
# the exact text -- punctuation, spacing, and the em dash -- is plain
# to read and impossible to assemble incorrectly.
LINE = (
    "In my defense: I rang at 7:00, you snoozed me six times and threw "
    "me across the room — I'm not an alarm clock anymore, I'm a hostage "
    "with a snooze button."
)


def write_entry() -> Path:
    """Write LINE to /output/entry.txt, or beside main.py as a fallback."""
    text = LINE + "\n"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target


if __name__ == "__main__":
    write_entry()
