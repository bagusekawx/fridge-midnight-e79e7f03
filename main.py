"""Midnight fridge diplomacy, bottled as a single deterministic line."""

import os
from pathlib import Path

CHEESE_NEGOTIATION = (
    "Opening the fridge at midnight is just checking whether the leftovers "
    "have forgiven me yet \u2014 they haven't, but the cheese is willing to negotiate."
)


def fridge_output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def serve_the_line() -> None:
    # One sentence only: the gate caps the entry at 280 characters.
    assert 1 <= len(CHEESE_NEGOTIATION) <= 280
    destination = fridge_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CHEESE_NEGOTIATION + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve_the_line()
