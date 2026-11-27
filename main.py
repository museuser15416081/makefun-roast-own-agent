import os
from pathlib import Path

ROAST = "My agent won't call it done until it's solved a problem it invented halfway through yours."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
