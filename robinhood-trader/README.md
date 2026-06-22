# Robinhood Watchlist Trader

A small tool that checks a watchlist of stocks against simple rules
(price threshold or simple-moving-average comparison) and, when a rule's
condition is met, shows you the proposed order and asks you to type `yes`
before it submits anything to your real Robinhood account. No trade is ever
placed without that explicit confirmation.

## Important warnings

- **No official API.** Robinhood does not publish a public trading API for
  individual accounts. This tool uses [`robin_stocks`](https://github.com/jmfernandes/robin_stocks),
  an unofficial library that talks to Robinhood's private mobile-app
  endpoints. Using it is against Robinhood's Terms of Service and could
  result in account restrictions, in addition to the normal risk of losing
  money trading.
- **Real money.** Once you type `yes` at a confirmation prompt, the order is
  submitted live to your account.
- Use at your own risk. Start with a single share / small dollar amounts
  while you get comfortable with how it behaves.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in your Robinhood login:
   ```
   cp .env.example .env
   ```
3. Copy `watchlist.example.json` to `watchlist.json` and edit the rules to
   match what you want to watch. Each entry:

   | field        | required for                     | meaning |
   |--------------|-----------------------------------|---------|
   | `symbol`     | always                            | ticker symbol |
   | `rule`       | always                            | `price_below`, `price_above`, `price_above_sma`, `price_below_sma` |
   | `threshold`  | `price_below` / `price_above`     | dollar price that triggers the rule |
   | `sma_period` | `price_above_sma` / `price_below_sma` | number of daily closes to average |
   | `action`     | always                            | `buy` or `sell` |
   | `quantity`   | always                            | number of shares |
   | `order_type` | always                            | `market` or `limit` |
   | `limit_price`| `order_type: limit`               | limit price for the order |

## Running

```
python run.py --watchlist watchlist.json
```

On first login, Robinhood may text or push you an MFA code — the script will
pause and ask you to type it in.

For each rule whose condition is currently true, you'll see something like:

```
--- Proposed Trade ---
Symbol:      AAPL
Action:      BUY
Quantity:    1
Order type:  market
Last price:  $148.20
Est. total:  $148.20
Submit this order to Robinhood? Type 'yes' to confirm:
```

Typing anything other than `yes` skips that order. Nothing is submitted
automatically.

## Suggested safer alternative

If you'd rather not rely on an unofficial library and risk your Robinhood
account, brokers like Alpaca offer an official, documented trading API
designed for this kind of automation. Worth considering if this becomes a
long-running or larger-scale project.
