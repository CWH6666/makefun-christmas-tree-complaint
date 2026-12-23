"""Title: Christmas at Six

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. I held this star up all night in a bone-dry stand and at six you
   come down and water the coffee maker? - strong, but star and stand
   compete with the thirst joke.
2. Three weeks of claws up my trunk, and all this time I have been
   standing over a gift-wrapped cat tree. - good irony, slower setup.
3. Winner below: the pitcher raises hope, the lifted tree skirt is
   the tree begging, and Mr. Coffee gets the water instead.

Revision note: the pitcher raises hope, the lifted skirt is the tree begging, and the water goes to Mr. Coffee instead. Final wording tightened after a test run.
"""

import os
from pathlib import Path

ENTRY = "Six a.m., I see the pitcher, I lift my tree skirt, and you water Mr. Coffee?"
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, six a.m. and still thirsty)")


if __name__ == "__main__":
    main()
