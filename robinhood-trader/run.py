#!/usr/bin/env python3
import argparse

from robinhood_trader.trader import run


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Check a watchlist against simple price/SMA rules and, for any "
            "rule whose condition is met, propose a Robinhood order that you "
            "must explicitly confirm before it is submitted."
        )
    )
    parser.add_argument(
        "--watchlist",
        default="watchlist.json",
        help="Path to the watchlist JSON file (default: watchlist.json)",
    )
    args = parser.parse_args()
    run(args.watchlist)


if __name__ == "__main__":
    main()
