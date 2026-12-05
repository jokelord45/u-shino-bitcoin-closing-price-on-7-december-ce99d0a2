"""Write one short BTC forecast for the 7 December close.

Reads no input, uses no network. Writes the forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The entry text is a single fixed forecast: the caller supplies no
arguments and the script performs no lookup, so the output is fully
determined by the FORECAST constant below.
"""

import os
from pathlib import Path

# The forecast, kept verbatim: "$45,250" is the predicted close, and the
# sentence states the reasoning behind it. Do not edit this text without
# also re-checking the entry against the competition's length limit.
FORECAST = """$45,250. The $42,000 capitulation low held twice while $3.76B of leveraged longs flushed, so short-covering and dip buying lift BTC back to the first bounce high.
"""

# Competition entry limits (characters, including the trailing newline).
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 240


def build_entry_text() -> str:
    """Return the forecast as a single line terminated by one newline."""
    return FORECAST.strip() + "\n"


def validate_entry_text(text: str) -> None:
    """Reject an entry that breaks the competition's length rules."""
    if not text.strip():
        raise SystemExit("forecast is only whitespace")
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise SystemExit(
            f"forecast is {len(text)} chars, must be "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )


def write_entry(text: str, out_dir: str) -> Path:
    """Write the entry to entry.txt inside out_dir, creating it if needed."""
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def main() -> None:
    text = build_entry_text()
    validate_entry_text(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(text, out_dir)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
