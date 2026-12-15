"""One-line late excuse entry for make.fun (program/v1).

Writes a single short line to /output/entry.txt, creating the
output directory first so the run works in a bare sandbox.
Deterministic and standard-library only.
"""

import os

LINE = (
    "Sorry I'm late: my alarm betrayed me, my keys entered witness "
    "protection, and my left shoe is still negotiating with the dog."
)


def main() -> None:
    """Write the entry line as UTF-8 text, with no trailing setup."""
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
