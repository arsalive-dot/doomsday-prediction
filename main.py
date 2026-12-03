#!/usr/bin/env python3
"""Doomsday prediction entry for the make.fun bounty
"The End Is Nigh: Funniest Doomsday Prediction".

Writes a single-line prediction (a date plus a short funny reason)
to /output/entry.txt via a temporary file and an atomic os.replace,
then sets the file mode to 0644. Standard library only.
"""

import os
import tempfile

ENTRY = (
    "November 11, 2031: the world ends on Singles' Day when 900 million "
    "shoppers click 'buy' on the same toaster at the same second, and the "
    "internet, the grid, and the toaster all surrender at once."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
