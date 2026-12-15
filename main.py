"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text an alarm clock sends its owner at 5 A.M.
The voice is a cheerful, faintly smug appliance delivering unwelcome news
as if it were a formal announcement, which keeps the joke on the clock's
personality rather than on familiar snooze-button material.
"""

import os
from pathlib import Path

# Revised after a first-read check: the 5 a.m. stamp puts the clock on
# stage at once, "delighted to report" carries the smug-appliance voice,
# and dropping the explanatory tail lets the custody punch land clean.
LINE = "It's 5 a.m., and I am delighted to report your blanket has lost custody of you."


def output_path() -> Path:
    """Return the entry file path the grader reads.

    MAKEFUN_OUTPUT_DIR wins when set (local runs and harnesses that
    redirect output); otherwise the competition's fixed /output path.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # One line, ending with a period, well inside the 1-140 character gate.
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
