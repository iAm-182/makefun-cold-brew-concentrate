import os

ENTRY = (
    "Mix 100g sea-salt coarse coffee + 500g cold water (1:5) in a jar. "
    "Stir, cover, steep 16h in fridge. Paper-strain. "
    "Dilute 1:2 with water. Secret: paper-filter out bitter fines."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
