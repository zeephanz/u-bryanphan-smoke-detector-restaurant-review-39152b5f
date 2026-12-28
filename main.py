import os

LINE = (
    "Ambience: candlelit by the hob. Meatloaf: flip-flop texture. "
    "Service: me, announcing every course from the ceiling."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
