"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the wallet's one-line review to /output/entry.txt and prints it.
The gate allows 1 to 199 characters of UTF-8 text.
"""

import os

LINE = (
    "★★☆☆☆ I contain three maxed cards, a gym fob unused since January, "
    "and $4 in coins he calls 'the emergency fund.' The emergency is him."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    # The inventory is the joke: maxed cards, a dead gym fob, and the
    # so-called emergency fund, itemised by the only witness present.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, cap is 199"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return LINE


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
