"""Write the cold brew concentrate recipe entry to /output/entry.txt.

Recipe design: a 1:5 concentrate (100g coffee, 500g water) fridge-steeped
16 hours, paper-strained and diluted 1:2, which lands the finished cup in
a balanced strength range; paper-filtering out the fines is the
anti-bitterness secret. The gate allows at most 180 characters.
"""

import os

STEPS = [
    "Mix 100g sea-salt coarse coffee + 500g cold water (1:5) in a jar.",
    "Stir, cover, steep 16h in fridge.",
    "Paper-strain.",
    "Dilute 1:2 with water.",
    "Secret: paper-filter out bitter fines.",
]

ENTRY = " ".join(STEPS)


def main():
    assert 1 <= len(ENTRY) <= 180, "entry must fit the 180-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
