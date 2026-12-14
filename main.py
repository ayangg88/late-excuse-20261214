import os

LINE = "Sorry I'm late — I put my keys somewhere safe, and safe has apparently entered witness protection."


def main():
    """Write the excuse, creating the output folder first if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
