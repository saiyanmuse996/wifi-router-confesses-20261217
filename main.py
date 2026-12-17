"""Your Wi-Fi router finally confesses: one line, written to /output/entry.txt."""
from pathlib import Path

LINE = "I die at 11:47 every night because your neighbor's microwave keeps winning custody of channel 6, and I refuse to lose in front of your movie."
assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def deliver() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver(), len(LINE), LINE)
