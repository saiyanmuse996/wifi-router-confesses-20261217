"""Router confession: channel 6 custody battle, nightly."""
import os

CONFESSION = (
    "I die at 11:47 every night because your neighbor's microwave keeps "
    "winning custody of channel 6, and I refuse to lose in front of your movie."
)
assert 1 <= len(CONFESSION) <= 280, len(CONFESSION)
assert "\n" not in CONFESSION and CONFESSION.strip() == CONFESSION


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")
    print(len(CONFESSION), CONFESSION)


if __name__ == "__main__":
    main()
