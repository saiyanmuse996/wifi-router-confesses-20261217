"""Third wheel router: one entry, written verbatim for the blind judge."""

import os

ENTRY = "I drop every night at 11:47 because your neighbor's microwave is flirting with channel 6, and I refuse to be the third wheel in my own house."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
