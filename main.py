#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes - make.fun entry (program/v1).

Writes one patch-note line for Planet Earth v2.0 to entry.txt next to this
script (the authoritative copy) and to /output/entry.txt (the gate the
sealed scorer reads). Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = "Fixed a bug where the tide rolled in while users were still on the beach; the ocean will now show a confirmation dialog before rising."

# The bounty gate: /output/entry.txt must hold UTF-8 text of 1-180
# characters, not only white space, on a single line. Fail loudly here
# instead of submitting a line the judge would never see.
if not (1 <= len(ENTRY) <= 180):
    raise ValueError(f"entry must be 1-180 characters, got {len(ENTRY)}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    # /output FIRST: the gate reads /output/entry.txt. In the grader /bot
    # is read-only, so the local copy is best effort only — it must never
    # be able to fail the run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    written = []
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(os.path.join(here, "entry.txt"))
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different patch note.
    for path in ["/output/entry.txt"] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
