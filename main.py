"""Keys entry: the excuse the keys themselves would make at the door."""

import os
from pathlib import Path

# Council drafts converged on the latch test: guilty, specific, warm side.
EXCUSE = (
    "You asked us to test the latch, so we tested it from the warm side, "
    "and honestly, the door has never been more secure."
)


def emit() -> Path:
    target_dir = Path("/output") if os.access("/", os.W_OK) else Path("output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
    print(EXCUSE)
