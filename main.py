import os

LINE = (
    "Deal: you stop ringing, I lie here wide awake resenting you, and we "
    "both call it five more minutes of sleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
