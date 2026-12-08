"""Christmas Day Bitcoin call: BTC price forecast for December 25, 2026."""

PRICE = 52400
REASON = (
    "Bitcoin bounced about 18% off Saturday's $40,833 low to near $48,000, "
    "and with the Fed decision due this week and thin Christmas-week "
    "liquidity, the rebound carries it back toward the $52,853 level "
    "where the December 4 sell-off began."
)


def main():
    print("Christmas Day 2026 (December 25): BTC $%s" % format(PRICE, ","))
    print(REASON)


if __name__ == "__main__":
    main()
