"""Keys entry: the excuse the keys themselves would make at the door.

The brief asks for one sentence, spoken by the keys, funny and
specific, with the joke landing in the last few words. Council
drafts converged on the latch test: the keys were only doing
their job, checking the lock worked, and they checked it from
the side with the kettle on. The guilt is real but small, and
the warm side of the door is doing most of the arguing.
"""

import os
from pathlib import Path

EXCUSE = (
    "You asked us to test the latch, so we tested it from the warm side, "
    "and honestly, the door has never been more secure."
)


def output_dir() -> Path:
    # The judge runs the program with /output ready; a local run
    # writes ./output instead, so the sentence can be eyeballed.
    if os.access("/", os.W_OK):
        return Path("/output")
    return Path("output")


def emit() -> Path:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
    print(EXCUSE)
