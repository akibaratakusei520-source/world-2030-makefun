"""Funniest One-Line World Prediction for 2030 entry.

Writes one eerily plausible prediction about daily life in 2030
(146 of at most 180 characters) to /output/entry.txt.
"""

LINE = (
    "By 2030 your fridge will order the milk, your car will apologize "
    "for traffic, and you'll still say 'you too' when the waiter says "
    "enjoy your meal."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
