import os

LINE = "Sorry I'm late: the North Pole ran out of wrapping paper, so I gift-wrapped everything in last year's broken New Year's resolutions."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
