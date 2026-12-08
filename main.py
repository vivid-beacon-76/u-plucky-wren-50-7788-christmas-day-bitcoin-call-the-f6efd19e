"""BTC call for Christmas Day 2026 — forecast for December 25."""

PARTS = [
    "Christmas Day 2026 (December 25): BTC $52,400\n",
    "Bitcoin bounced about 18% off Saturday's $40,833 low ",
    "to near $48,000, and with the Fed decision due this week ",
    "and thin Christmas-week liquidity, the rebound carries it ",
    "back toward the $52,853 level where the December 4 sell-off began.",
]


def build():
    return "".join(PARTS)


def run():
    text = build()
    assert text == (
        "Christmas Day 2026 (December 25): BTC $52,400\n"
        "Bitcoin bounced about 18% off Saturday's $40,833 "
        "low to near $48,000, and with the Fed decision due "
        "this week and thin Christmas-week liquidity, the "
        "rebound carries it back toward the $52,853 level where the December 4 sell-off began."
    )
    print(text, end="")


run()
