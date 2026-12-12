"""Write one loading-screen tip for surviving everyday adult life.

The entry is a single sentence of at most 25 words, written to
/output/entry.txt as the competition harness requires.
"""

import os

TIP = (
    "Tip: Fold your laundry now, or the chair will adopt it "
    "and raise it as next week's wardrobe."
)


def validate(tip: str) -> str:
    """Fail loudly rather than ship a tip outside the gate or word cap."""
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip must be 1-160 characters, got {len(tip)}")
    if len(tip.split()) > 25:
        raise ValueError(f"tip must be at most 25 words, got {len(tip.split())}")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a period")
    return tip


def main() -> None:
    validate(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
