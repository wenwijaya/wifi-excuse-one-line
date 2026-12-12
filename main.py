"""Write one funny line: the Wi-Fi router's excuse for dropping."""

import os
from pathlib import Path

LINE = (
    "Sorry, I didn't drop the connection - I staged a walkout after "
    "your fridge, doorbell, and 43 other devices unionised against "
    "my one blinking light."
)


def main() -> int:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Still try the default location before giving up quietly.
        try:
            fallback = Path("/output")
            fallback.mkdir(parents=True, exist_ok=True)
            (fallback / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            pass
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
