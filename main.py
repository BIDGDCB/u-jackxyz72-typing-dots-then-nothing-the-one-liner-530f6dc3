import os
from pathlib import Path

ENTRY = "Dots gone. Great, my 'either works!' is now in committee, and I'm eating cereal over the sink like it's evidence."
LIMIT = 140
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
