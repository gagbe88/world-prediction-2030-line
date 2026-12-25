import os
import sys
from pathlib import Path

PREDICTION = (
    "By 2030 menus will mark the expensive dishes human made the way they mark "
    "gluten free today, and nobody at the table will question the surcharge."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(PREDICTION, encoding="utf-8")
    print(f"{len(PREDICTION)} characters written to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
