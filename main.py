#!/usr/bin/env python3
"""Write a three-step rescue for burnt rice.

The method never stirs the pot, because stirring drags the
scorched crust up through the good grains. Instead the top
two-thirds are lifted into a wide warm bowl, spread thin so
the smoky steam can escape, then rested under a clean towel
before a final fork-fluff separates the grains for serving.

Running this program writes those three steps as one block of
text to entry.txt in the directory named by the environment
variable MAKEFUN_OUTPUT_DIR, or to /output/entry.txt when it
is unset. The directory is created if needed, the output is
deterministic UTF-8, and nothing is written into the repo.
"""

import os
from pathlib import Path

# The rescue: 245 characters, exactly three steps, gate 280.
ENTRY = (
    "1. Don't stir: lift only the top two-thirds into a wide warm "
    "bowl, stopping above the scorched crust. 2. Spread thin and "
    "let smoky steam escape 2 minutes. 3. Cover with a clean towel "
    "3 minutes, then fork-fluff the separate grains and serve warm."
)


def target_path() -> Path:
    """Return where entry.txt should be written."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    """Write the three steps with one trailing newline."""
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    destination = target_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Explicit bytes keep the file identical across runs.
    destination.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
