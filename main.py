"""Save the burnt rice in exactly three steps, inside 280 chars."""
"""Save the burnt rice in exactly three steps (1-280 chars)."""
import os
from pathlib import Path

ENTRY = """1. Off heat—don't stir/scrape. Spoon pale top rice into a clean bowl, leaving crust plus a thin layer above.
2. Lay white bread on top, cover 5 min to soak up burnt smell; discard bread and dark grains.
3. Fork-fluff, vent steam 1 min, no added water—fluffy, separate grains."""

def main() -> None:
    # Exactly three steps, within the 1-280 character gate.
    assert ENTRY.count("\n") == 2
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
