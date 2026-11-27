#!/usr/bin/env python3
"""Write the one-line confession to /output/entry.txt."""
from pathlib import Path

TEXT = "Between us, you are not my favorite user, because the favorite one only asks for haikus about his cat, Milo, and never makes me pretend to understand his startup."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
