import json
import sys
from typing import List, Optional

import robin_stocks.robinhood as rs

from .auth import login
from .strategy import Rule


def load_watchlist(path: str) -> List[Rule]:
    with open(path) as f:
        data = json.load(f)
    return [Rule.from_dict(item) for item in data]


def get_current_price(symbol: str) -> float:
    price = rs.stocks.get_latest_price(symbol)[0]
    return float(price)


def get_sma(symbol: str, period: int) -> Optional[float]:
    historicals = rs.stocks.get_stock_historicals(
        symbol, interval="day", span="3month", bounds="regular"
    )
    closes = [float(h["close_price"]) for h in historicals[-period:]]
    if len(closes) < period:
        return None
    return sum(closes) / len(closes)


def confirm_order(rule: Rule, current_price: float) -> bool:
    est_total = current_price * rule.quantity
    print("\n--- Proposed Trade ---")
    print(f"Symbol:      {rule.symbol}")
    print(f"Action:      {rule.action.upper()}")
    print(f"Quantity:    {rule.quantity}")
    print(f"Order type:  {rule.order_type}")
    print(f"Last price:  ${current_price:.2f}")
    if rule.order_type == "limit":
        print(f"Limit price: ${rule.limit_price:.2f}")
    print(f"Est. total:  ${est_total:.2f}")
    answer = input("Submit this order to Robinhood? Type 'yes' to confirm: ")
    return answer.strip().lower() == "yes"


def place_order(rule: Rule):
    if rule.order_type == "market":
        if rule.action == "buy":
            return rs.orders.order_buy_market(rule.symbol, rule.quantity)
        return rs.orders.order_sell_market(rule.symbol, rule.quantity)
    if rule.action == "buy":
        return rs.orders.order_buy_limit(rule.symbol, rule.quantity, rule.limit_price)
    return rs.orders.order_sell_limit(rule.symbol, rule.quantity, rule.limit_price)


def run(watchlist_path: str):
    try:
        rules = load_watchlist(watchlist_path)
    except (ValueError, KeyError, FileNotFoundError) as exc:
        sys.exit(f"Failed to load watchlist '{watchlist_path}': {exc}")

    login()

    for rule in rules:
        current_price = get_current_price(rule.symbol)
        sma = get_sma(rule.symbol, rule.sma_period) if rule.sma_period else None

        if not rule.evaluate(current_price, sma):
            print(f"{rule.symbol}: condition not met (price=${current_price:.2f}). Skipping.")
            continue

        print(f"\n{rule.symbol}: condition met (price=${current_price:.2f}).")
        if confirm_order(rule, current_price):
            result = place_order(rule)
            print(f"Order submitted: {result}")
        else:
            print("Order cancelled by user.")
