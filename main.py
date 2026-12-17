#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Formula: [Name]: [page] says [current fact]; [section] still says "
    "\"[quoted old claim]\" — want my [N-line] fix?\n"
    "Example: Maya: pricing page says $29/mo; the FAQ still says "
    "\"free through Dec 31, 2025\" — want my two-line fix?"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs outside the harness may not be able to create /output.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
