"""make.fun entry: Release Notes From Real Life.

Writes one brutally honest changelog line, at most 160 characters,
for an everyday habit, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "v2.4.1 \u2014 Fixed: saying \u2018just one more episode\u2019 at 11pm. Known issue: still doing it. Won\u2019t fix: the snooze button, which has union protection."

MAX_CHARS = 160


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
