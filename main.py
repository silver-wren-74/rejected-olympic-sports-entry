import os

LINE = (
    "Synchronised Queueing: four nations, one open checkout, and gold "
    "decided by photo finish when the favourite forgets her loyalty card."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
