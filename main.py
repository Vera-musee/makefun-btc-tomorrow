"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one line (max 160 characters) to <output_dir>/entry.txt.
Standard library only, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "BTC closes tomorrow at $45,800: spot ETF outflows and forced "
    "liquidations below $46,000 keep sellers in control."
)
LIMIT = 160


def build_line() -> str:
    """Return the line, rejecting accidental double spaces."""
    text = LINE.strip()
    if "  " in text:
        raise ValueError("line contains a double space")
    return text


def main() -> None:
    text = build_line()
    if not text or len(text) > LIMIT or "\n" in text:
        raise ValueError(f"line must be 1-{LIMIT} characters, one line")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
