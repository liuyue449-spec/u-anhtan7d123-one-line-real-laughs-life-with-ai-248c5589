"""Write the one-line entry for the make.fun competition."""

import os
from pathlib import Path

# A single original line (under the 140-character cap): the comedy is in
# the escalation from birthdays to a conspiracy theory to Dad and the
# mute button, which is exactly how a family group chat actually reads.
LINE = (
    "My AI assistant summarized our family group chat as: three birthdays, "
    "one conspiracy theory, and Dad still asking how to unmute."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
