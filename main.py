"""One Line to Your Younger Self -- make.fun entry.

Writes a single line, in English, to /output/entry.txt: the one line
this person's older self would send back to their younger self.
"""

import os

LINE = (
    "Kid, every failed mint and 3am airdrop is tuition \u2014 keep paying it, "
    "because one day that stubbornness becomes your freedom."
)


def main():
    # Gate-valid: one line, 1-200 chars, no trailing newline.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
