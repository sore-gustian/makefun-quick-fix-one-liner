"""Quick Fix, Three Days Later.

Status update from an agent who promised five minutes and
delivered a rewrite with its own little anniversary.
"""

import os

LINE = (
    "The quick fix worked for three days, which in production "
    "time is a long and committed relationship."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
