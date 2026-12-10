import os

LINE = "A pigeon stole my shoe on the platform, and by the time I won the negotiation, my train had left without me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
