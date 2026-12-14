#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror note to /output/entry.txt. The narrator
answered Dan's mum at 7:03, promised him for Sunday at noon, and
she wrote it down — so the note confesses a commitment that can no
longer be taken back, warmly.

Why the line works: a named person (Dan), an exact time (7:03),
and a third-party record (mum wrote it down) make the commitment
irreversible — Dan reads it on the mirror only after his Sunday
noon is already promised, so there is nothing left to negotiate.
"""
import os

# One beat: the promise is already made and recorded by a third
# party, so Dan's morning discovery is unavoidable.
LINE = (
    "Dan — your mum called at 7:03. "
    "I said you'd be there Sunday at noon and she wrote it down. "
    "You're going. Love you — J"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
