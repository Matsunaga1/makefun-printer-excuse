"""Entry for make.fun's "The Printer Excuse Open".

Writes a single excuse line (scorer cap 160 characters) for the
moment the printer dies with a deadline on the line.
"""

import os

FIRST_HALF = "It printed 400 pages of someone else's boarding passes "
SECOND_HALF = "and then retired early, so technically it finished a job today — just not yours."
EXCUSE = FIRST_HALF + SECOND_HALF


def main() -> None:
    assert len(EXCUSE) <= 160, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
