"""Write a reusable cold-email subject-line formula and one filled example."""

from pathlib import Path

ENTRY = """Formula: [Name], [similar company] [result] in [timeframe], no [usual cost]
Example: Maya, Northwind cut churn 23% in 60 days, no new hires"""

MAX_CHARS = 280
MAX_WORDS = 40  # entry must stay under this


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) < MAX_WORDS, len(ENTRY.split())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(f"{len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
