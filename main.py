import os

LINE = "BTC: $94,250 next Friday, Dec 18 — relentless spot-ETF inflows keep buying every dip, starving sellers of the supply needed to push lower."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
