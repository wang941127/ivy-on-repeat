"""Song on repeat — make.fun one-line entry.

Writes one line (1-200 characters) naming the song kept on repeat
longest and the moment that keeps the replay button pressed.
"""

import os

LINE = (
    "'Ivy' by Frank Ocean, 214 plays since October: I rewind the last "
    "forty seconds where his voice cracks, sitting in the parked car, "
    "because going inside would mean the day actually ended."
)

assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
