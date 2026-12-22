"""Write the two-hundred-fourteenth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My neighbor read your text over the fence, told 6 houses, "
    "and now I'm block gossip."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
