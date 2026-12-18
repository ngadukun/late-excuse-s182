#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Prints one original excuse line and writes it to output.txt and
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to this script's
directory). Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

EXCUSE = (
    "My snooze button got a restraining order, so my alarm "
    "must stay nine minutes away from me."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    payload = EXCUSE + "\n"
    for name in ("output.txt", "entry.txt"):
        (destination / name).write_text(payload, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
