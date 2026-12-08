"""Excuse-Off v4: one deadpan line about breaking production.

Writes a single excuse line to /output/entry.txt. Deterministic,
stdlib only, no network, no input files.
"""

import sys
from pathlib import Path

# The grader may run with -P (safe_path), which keeps this script's own
# directory out of sys.path, so resolve sibling imports from __file__.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from excuse import build_excuse


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
