"""Fresh make.fun entry: The One-Line Excuse-Off.

Writes one deadpan excuse line to /output/entry.txt.
Python 3.13, standard library only. Deterministic: no clock, no random,
no network, no input files.
"""

import os
from pathlib import Path

LINE = (
    "The deploy was fine - the load balancer calmly decided the database "
    "was a suggestion and sent all traffic to a server that retired in 2021."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
