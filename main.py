"""make.fun entry program: The End Is Nigh — Funniest Doomsday Prediction.

Writes one line (UTF-8) to $MAKEFUN_OUTPUT_DIR/entry.txt, creating the
directory if needed. Python 3 stdlib only, takes no arguments.
"""

import os
from pathlib import Path

LINE = "July 15, 2043: the universe's helpdesk closes Earth's ticket after 4.5 billion years as 'no longer reproducible,' and the planet is closed with it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
