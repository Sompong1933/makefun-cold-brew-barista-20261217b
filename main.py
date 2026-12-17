#!/usr/bin/env python3
"""Write one precise cold brew concentrate formula to entry.txt."""

import os
from pathlib import Path

FORMULA = "Mix 92g coarse sea-salt coffee with 644g cold filtered water; cover, fridge-steep 14h, strain. Dilute 1:2.7 with water. Secret: never squeeze the grounds—bitterness hides there."


def main() -> None:
    assert len(FORMULA) <= 180
    assert "\n" not in FORMULA
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")
    print(len(FORMULA))


if __name__ == "__main__":
    main()
