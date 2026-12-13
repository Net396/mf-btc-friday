"""Entry: Bitcoin next Friday, one number and one reason.

Spot was about $47,900 on 2026-12-13 after the Dec 10 flush from
about $50,400 to $46,700. The bounce stalls under $48,300
resistance; thin December liquidity favours one more liquidation leg down.
"""
import os

TEXT = (
    "$46,850 next Friday: the bounce off $46,700 is stalling under "
    "$48,300 resistance after Dec 10's flush, and thin December "
    "liquidity lets one more liquidation leg run before real bids step back in."
)


def main():
    assert "\n" not in TEXT and "$46,850" in TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
