"""Write the midnight-fridge one-liner to /output/entry.txt."""

import os

# One sentence, 150 characters: the chicken stares back, so the
# narrator knocks like it might be dressed by then.
LINE = (
    "I opened the fridge at midnight, saw the leftover chicken staring "
    "back, closed the door, counted to ten, and knocked like it might "
    "be dressed by then."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
