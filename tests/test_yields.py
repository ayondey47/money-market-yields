import pytest

from mmyields import (
    all_yields,
    bank_discount_yield,
    bond_equivalent_yield,
    effective_annual_yield,
    holding_period_yield,
    mmy_from_bank_discount,
    money_market_yield,
    price_from_discount,
)

# Worked example: $100 face, $98 price, 90 days.
F, P, T = 100.0, 98.0, 90


def test_bank_discount_yield():
    assert bank_discount_yield(F, P, T) == pytest.approx(0.08)   # 2/100 * 4


def test_holding_period_yield():
    assert holding_period_yield(F, P, T) == pytest.approx(2 / 98)


def test_money_market_yield():
    assert money_market_yield(F, P, T) == pytest.approx((2 / 98) * 4)


def test_bond_equivalent_yield():
    assert bond_equivalent_yield(F, P, T) == pytest.approx((2 / 98) * 365 / 90)


def test_effective_annual_yield():
    assert effective_annual_yield(F, P, T) == pytest.approx((1 + 2 / 98) ** (365 / 90) - 1)


def test_yield_ordering():
    y = all_yields(F, P, T)
    # BDY understates; MMY and BEY are higher; EAY (compounded) is highest.
    assert y.bank_discount < y.money_market < y.bond_equivalent < y.effective_annual


def test_price_from_discount_roundtrip():
    bdy = bank_discount_yield(F, P, T)
    assert price_from_discount(F, bdy, T) == pytest.approx(P)


def test_mmy_from_bdy_matches_direct():
    bdy = bank_discount_yield(F, P, T)
    assert mmy_from_bank_discount(bdy, T) == pytest.approx(money_market_yield(F, P, T))


def test_validation():
    with pytest.raises(ValueError):
        bank_discount_yield(0, 98, 90)
    with pytest.raises(ValueError):
        holding_period_yield(100, 110, 90)      # price above face
    with pytest.raises(ValueError):
        money_market_yield(100, 98, 0)
