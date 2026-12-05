"""Write one short BTC forecast for the 7 December close.

Reads no input, uses no network. Writes the forecast to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

FORECAST = """$45,250. The $42,000 capitulation low held twice while $3.76B of leveraged longs flushed, so short-covering and dip buying lift BTC back to the first bounce high.
"""


def main() -> None:
    text = FORECAST.strip() + "\n"
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"forecast is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise SystemExit("forecast is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
