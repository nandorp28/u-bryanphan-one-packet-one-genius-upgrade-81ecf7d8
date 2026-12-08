"""One Packet, One Genius Upgrade entry.

Writes the single-sentence noodle upgrade to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Mash one ivory cube of fermented tofu into the steaming broth: "
    "it melts silky and wine-funky, turning the soup milky-gold until "
    "each strand tastes creamy, deep and faintly wild."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry must be 1-180 non-whitespace characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("entry.txt read-back does not match the entry")


if __name__ == "__main__":
    main()
