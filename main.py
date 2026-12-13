"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = "This mirror has seen your 3 a.m. face and still thinks you're the cute one."


def main() -> None:
    assert 1 <= len(NOTE) <= 140 and "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
