"""Cron Job Confessions: one-line excuse, at most 140 characters."""

LINE = (
    "Confession: I stored 'every 1 month' as just 1, lost the unit, "
    "and cron guessed minutes, confidently, 1,440 times a day."
)


def build_entry() -> str:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    return LINE


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_entry())


if __name__ == "__main__":
    main()
