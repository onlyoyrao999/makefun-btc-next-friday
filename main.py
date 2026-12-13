"""BTC next-Friday forecast entry."""
import os

LINE = (
    "BTC: $94,250 next Friday, Dec 18 — steady spot-ETF inflows "
    "keep buying every dip, leaving sellers too little supply to push lower."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
