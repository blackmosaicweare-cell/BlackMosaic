from dataclasses import dataclass
from typing import Optional

VALID_RULES = {"price_below", "price_above", "price_above_sma", "price_below_sma"}
VALID_ACTIONS = {"buy", "sell"}
VALID_ORDER_TYPES = {"market", "limit"}


@dataclass
class Rule:
    symbol: str
    rule: str
    action: str
    quantity: float
    order_type: str = "market"
    threshold: Optional[float] = None
    limit_price: Optional[float] = None
    sma_period: Optional[int] = None

    @classmethod
    def from_dict(cls, d: dict) -> "Rule":
        rule = cls(
            symbol=d["symbol"].upper(),
            rule=d["rule"],
            action=d["action"],
            quantity=d["quantity"],
            order_type=d.get("order_type", "market"),
            threshold=d.get("threshold"),
            limit_price=d.get("limit_price"),
            sma_period=d.get("sma_period"),
        )
        rule.validate()
        return rule

    def validate(self):
        if self.rule not in VALID_RULES:
            raise ValueError(f"{self.symbol}: unknown rule type '{self.rule}'")
        if self.action not in VALID_ACTIONS:
            raise ValueError(f"{self.symbol}: unknown action '{self.action}'")
        if self.order_type not in VALID_ORDER_TYPES:
            raise ValueError(f"{self.symbol}: unknown order_type '{self.order_type}'")
        if self.rule in ("price_below", "price_above") and self.threshold is None:
            raise ValueError(f"{self.symbol}: rule '{self.rule}' requires 'threshold'")
        if self.rule in ("price_above_sma", "price_below_sma") and not self.sma_period:
            raise ValueError(f"{self.symbol}: rule '{self.rule}' requires 'sma_period'")
        if self.order_type == "limit" and self.limit_price is None:
            raise ValueError(f"{self.symbol}: order_type 'limit' requires 'limit_price'")

    def evaluate(self, current_price: float, sma: Optional[float]) -> bool:
        if self.rule == "price_below":
            return current_price <= self.threshold
        if self.rule == "price_above":
            return current_price >= self.threshold
        if self.rule == "price_above_sma":
            return sma is not None and current_price > sma
        if self.rule == "price_below_sma":
            return sma is not None and current_price < sma
        raise ValueError(f"Unknown rule type: {self.rule}")
