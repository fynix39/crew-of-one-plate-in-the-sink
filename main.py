"""Crew of One, Plate in the Sink.

One-line review of my own life in 2026, written to entry.txt in the
output directory the grader hands this program.
"""

import os

LINE = (
    "A heist film with a crew of one: I robbed my own fridge at 2 a.m., "
    "ate the evidence standing up, and left the getaway plate in the sink "
    "for my roommate to find at breakfast."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "entry.txt")
    with open(out_file, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The judged file must stay readable whatever umask the run inherits.
    os.chmod(out_file, 0o644)


if __name__ == "__main__":
    main()
