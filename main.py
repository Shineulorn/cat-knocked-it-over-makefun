"""The cat files its official incident report."""

from pathlib import Path

# Zero remorse was detected at any point during the inspection.
CAT_LINE = (
    "I only wanted to check if your glass smelled like tuna water; "
    "it did not survive the inspection."
)
CAP = 280


def report() -> None:
    assert 1 <= len(CAT_LINE) <= CAP, len(CAT_LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CAT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    report()
