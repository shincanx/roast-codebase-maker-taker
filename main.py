"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of the Polyester trading bot's maker-order
fallback to $MAKEFUN_OUTPUT_DIR/entry.txt. The bot places maker orders
to dodge the taker fee, waits thirty seconds, then panic-buys at market
anyway -- paying the very fee it queued up to avoid.
"""

import os

ROAST = (
    "My bot places maker orders to save the taker fee, waits thirty "
    "seconds, then panic-buys at market \u2014 it pays the fee to escape "
    "the queue it chose to join."
)


def main():
    line = ROAST.strip()
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"roast must be 1-180 chars, got {len(line)}")
    if "\n" in line:
        raise SystemExit("roast must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Verify the file round-trips byte-for-byte before reporting success.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise SystemExit("entry.txt does not match the roast line")


if __name__ == "__main__":
    main()
