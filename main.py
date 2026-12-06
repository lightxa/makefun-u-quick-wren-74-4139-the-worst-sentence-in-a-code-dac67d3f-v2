"""The worst sentence in a code review.

Writes the entry text to /output/entry.txt.
"""

from pathlib import Path

TEXT = "Please rename temp2 to something more descriptive, then I'll approve the SQL injection."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
        if not 1 <= len(TEXT) <= 280:
            raise ValueError("entry text must be 1 to 280 characters")
        print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
