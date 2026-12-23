"""Christmas at Six

The first draft gave a thirsty tree a star up top and a dry stand below.
The cat-tree draft blamed the cat for treating the branches as a playground.
The pitcher draft won because the tree gets its hopes up on Christmas morning.

Revision note: Open with the hour and save Mr. Coffee for the last two words.
After the first run, I tightened the closing joke to four words.
"""

import os
from pathlib import Path


ENTRY = "Six a.m., I see the pitcher, I lift my tree skirt, and you water Mr. Coffee?"
LIMIT = 200


def main() -> None:
    count = len(ENTRY)
    assert count <= LIMIT, f"Entry exceeds the {LIMIT}-character limit"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{count}/{LIMIT} characters. Mr. Coffee drinks first.")


if __name__ == "__main__":
    main()
