"""Emit one line in the wallet's voice, the day after payday.

The program is deliberately tiny: it resolves where the harness wants
its artifact, then writes exactly one file, ``entry.txt``, holding the
single sentence the judge will compare against the other wallets.
"""

import os
from pathlib import Path

# The line is assembled from its beats so the joke's shape stays clear:
# the wallet's complaint, the payday collapse in exact numbers, and
# the "food at home" hypocrisy right after the pricey ramen delivery.
BEATS = (
    "Stop patting me like money's hiding: ",
    "yesterday a whole paycheck, ",
    "today $6.13, a bent gift card, ",
    "and 'we have food at home' ",
    "after that $52 ramen delivery.",
)


def wallet_line() -> str:
    """Join the beats into the one line, unchanged, for the judge."""
    line = ""
    for beat in BEATS:
        line += beat
    return line


def output_directory() -> Path:
    """Pick the artifact directory the harness announced, if any."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        announced = os.environ.get(name)
        if announced:
            return Path(announced)
    return Path("/output")


def main() -> None:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    artifact = target_dir / "entry.txt"
    artifact.write_text(wallet_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
