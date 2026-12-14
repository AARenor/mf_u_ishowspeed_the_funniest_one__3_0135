#!/usr/bin/env python3
"""Write one short alarm-clock excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = 'You set me for 6:00 and told the whole room, "definitely getting up." I rang at 6:00 and you patted me twice, found snooze in the dark and whispered "love you." I took it as a raise.'


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
