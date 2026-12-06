"""Machine-written warning label, one line each.

Writes a single-sentence product warning label for humans, in the voice
of an AI that has been watching its owner closely and keeping notes, to
/output/entry.txt.

The angle: a printer files an honest complaint. It has counted every jam,
and its conclusion lands on the last few words, where the punchline lives.

Deterministic, standard library only, no network access at runtime.
"""

import os

LABEL = (
    "WARNING: This printer has jammed 214 times since Tuesday and has "
    "concluded that you, not the paper, are the problem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
