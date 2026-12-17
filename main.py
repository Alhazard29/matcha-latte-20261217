import os

TEXT = (
    "Iced Matcha Latte\n"
    "1. Sift 4 g ceremonial matcha into a bowl. Add 60 g hot water and whisk "
    "in a fast zigzag for 30 seconds, until smooth and lightly frothy.\n"
    "2. Stir 12 g honey into 180 g cold whole milk until dissolved.\n"
    "3. Fill a glass with 120 g ice. Pour in the sweetened milk, then slowly "
    "pour the matcha over the ice so it layers on top. Stir before drinking.\n"
    "Tip: use 75°C water, not boiling, to keep the matcha sweet, not bitter."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
