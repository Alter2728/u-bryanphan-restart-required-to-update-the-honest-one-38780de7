"""Entry for the make.fun bounty "Restart Required to Update: The Honest
One-Line Popup".

Prize pool: $10 across 5 paid places ($4.00 / $2.50 / $1.75 / $1.00 /
$0.75).

Gate: this program must write ``/output/entry.txt`` as UTF-8 containing
1-199 characters, exactly one line, and non-empty. Anything over 199
characters, spanning more than one line, or empty fails the gate.

Pairwise judging criteria, in order:
    1. A brutally honest 'Restart Required to Install Updates' popup
       line that interrupts someone mid-work; an off-subject entry
       loses to any such line.
    2. Earns an instant laugh through wit, making the update
       interruption funny rather than merely annoying.
    3. Feels painfully realistic: it lands during work that matters
       and the honesty stings.
    4. Shows sharp comedic timing, with the restart arriving at the
       worst possible moment.
    5. Uses vivid specificity, with concrete details that make the
       interrupted work and the popup feel particular rather than
       generic.

Selection: five candidates were run through the local judge filter
(``judge_text.py``) with the criteria verbatim and in order and
``--max-chars 199``. Ollama was unavailable, so the filter used its
heuristic fallback; the top score was 76/100 and the filter
recommended this line (index 0). The runners-up promised tabs
restored in the wrong order, a decorative "Remind me tomorrow", three
fixed bugs traded for one new one at 9:01 a.m., and saving your work,
tabs, and dignity with only two coming back.

Why the winner works: the popup confesses it waited for the worst
possible moment -- thesis, 40 tabs, and one unsaved invoice all open
at once -- which is the exact mid-work pile-up the brief names, and
the closing shrug ("updates are best installed during a small
personal crisis") turns the interruption into the joke in one read.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart required: we waited until your thesis, 40 tabs, and that "
    "one unsaved invoice were all open, because updates are best "
    "installed during a small personal crisis."
)


def check(text: str) -> str:
    """Validate *text* against the bounty gate and return it unchanged.

    Raises ValueError with a plain reason if any rule is broken.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text or "\t" in text:
        raise ValueError("entry must not contain doubled spaces or tabs")
    if "..." in text or "\u2026" in text:
        raise ValueError("entry must not contain an ellipsis")
    if not text.isascii():
        raise ValueError("entry must use plain ASCII punctuation only")
    if not text.lower().startswith("restart"):
        raise ValueError("entry must open as a restart popup")
    if any(f" {mark}" in text for mark in ".,!?;:"):
        raise ValueError("entry must not have a space before punctuation")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if len(text) > 180 and "," not in text:
        raise ValueError("a long popup needs a comma beat to land in one read")
    return text


def main() -> None:
    """Write the checked entry, then read it back and re-check it."""
    line = check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(line, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    check(written)
    if written != line:
        raise ValueError("read-back does not match the entry that was written")

    print(f"{len(written)} characters: {written}")


if __name__ == "__main__":
    main()
