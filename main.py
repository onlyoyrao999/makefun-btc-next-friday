import os

LINE = "Bitcoin: $94,250 next Friday, Dec 18 — persistent spot-ETF inflows are absorbing every dip faster than sellers can replenish supply."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
