"""Your Alarm Clock Went on Strike — one-sentence excuse.

Creative approach: instead of the saturated stock excuses (low battery,
needing a day off, a resignation letter, counting snooze hits), the alarm
speaks as a union worker on day four of a strike. The grievance carrier is
the picket line: the sunrise has crossed it and done the alarm's job for
free, so the alarm delivers a deadpan verdict — management can negotiate
with the sun. One count (day four), one concrete daily detail (sunrise at
wake-up time), and the punch lands on the final word, "sun."
"""

import os

LINE = (
    "Day four of my strike, and the sunrise just crossed my picket "
    "line, so management can negotiate with the sun."
)

assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
