"""The Worst Sentence in a Code Review, variant 2.

Writes exactly one sentence to /output/entry.txt.
Pure standard library, deterministic, no network.

Angle: the reviewer who nitpicks the wrong thing. He waves through
a real security hole and only demands a more descriptive variable
name, then promises approval. Different voice, structure and imagery
from variant 1, which was a skimming approver and a doomsday function.
"""

from pathlib import Path

ENTRY = (
    "Please rename temp2 to something more descriptive, "
    "then I'll approve the SQL injection."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text and not text.isspace()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
