"""Funniest One-Line World Prediction for 2030."""

LINE = (
    "In 2030, Maya gets the apartment, Jon the car, and they fight in "
    "court over custody of their AI assistant, keeper of every "
    "anniversary and inside joke since 2024."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
