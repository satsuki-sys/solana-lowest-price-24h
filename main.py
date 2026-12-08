"""Solana 24-hour low-price call.

A tiny deterministic program: it assembles one bold prediction line
from the fixed inputs below and saves that line to /output/entry.txt.
Nothing here touches the network, reads a secret, or rolls a die —
the same run always yields the same file.
"""

from pathlib import Path


def build_call() -> str:
    """Compose the single prediction line from the anchored facts."""
    level = "$53.02"
    horizon = "the next 24 hours"
    weekly_low = "the Dec 5 weekly low"
    slide = "a 17% slide over seven days"
    broken_floor = "the Dec 6 floor giving way"
    return (
        f"**{level} is Solana's lowest price in {horizon} — "
        f"{weekly_low} marks the bottom after {slide}, "
        f"with {broken_floor}.**"
    )


def save_call(line: str, destination: Path) -> None:
    """Write the call to its destination, creating folders as needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    prediction = build_call()
    save_call(prediction, Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
