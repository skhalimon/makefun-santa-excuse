#!/usr/bin/env python3
# Santa excuse entry: emit Santa's one-line late-delivery excuse.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "Sorry I'm late: your chimney had a 'no solicitors' sign, so I had "
    "to wait while the reindeer forged a delivery permit."
)


def emit() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > 280:
        raise SystemExit("bad line")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
