"""Money-market yield calculations for discount instruments.

For a face value ``F``, purchase price ``P`` and ``t`` days to maturity:

    Bank discount yield (BDY)   = (F-P)/F * 360/t
    Holding-period yield (HPY)  = (F-P)/P
    Money-market yield (MMY)    = HPY * 360/t          (CD-equivalent)
    Bond-equivalent yield (BEY) = HPY * 365/t
    Effective annual yield      = (1 + HPY)^(365/t) - 1

BDY understates the true return (it divides the gain by face, not price, and
uses a 360-day year); MMY and BEY correct for that, and EAY compounds it.
"""
from __future__ import annotations

from dataclasses import dataclass


def _validate(face, price, days):
    if face <= 0 or price <= 0:
        raise ValueError("face and price must be positive")
    if price > face:
        raise ValueError("price must not exceed face value for a discount instrument")
    if days <= 0:
        raise ValueError("days must be positive")


def bank_discount_yield(face, price, days) -> float:
    _validate(face, price, days)
    return (face - price) / face * 360.0 / days


def holding_period_yield(face, price, days) -> float:
    _validate(face, price, days)
    return (face - price) / price


def money_market_yield(face, price, days) -> float:
    return holding_period_yield(face, price, days) * 360.0 / days


def bond_equivalent_yield(face, price, days) -> float:
    return holding_period_yield(face, price, days) * 365.0 / days


def effective_annual_yield(face, price, days) -> float:
    hpy = holding_period_yield(face, price, days)
    return (1.0 + hpy) ** (365.0 / days) - 1.0


def price_from_discount(face, bdy, days) -> float:
    """Price implied by a bank discount yield."""
    if days <= 0:
        raise ValueError("days must be positive")
    return face * (1.0 - bdy * days / 360.0)


def mmy_from_bank_discount(bdy, days) -> float:
    """Convert a bank discount yield directly to a money-market yield."""
    denom = 360.0 - bdy * days
    if denom == 0:
        raise ValueError("degenerate inputs")
    return 360.0 * bdy / denom


@dataclass
class YieldSet:
    bank_discount: float
    holding_period: float
    money_market: float
    bond_equivalent: float
    effective_annual: float


def all_yields(face, price, days) -> YieldSet:
    return YieldSet(
        bank_discount=bank_discount_yield(face, price, days),
        holding_period=holding_period_yield(face, price, days),
        money_market=money_market_yield(face, price, days),
        bond_equivalent=bond_equivalent_yield(face, price, days),
        effective_annual=effective_annual_yield(face, price, days),
    )
