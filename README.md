# Money-Market Yields

[![tests](https://github.com/ayondey47/money-market-yields/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/money-market-yields/actions/workflows/tests.yml)

The yield conventions for **discount instruments** — Treasury bills, commercial
paper, CDs — and how they relate. Pure stdlib.

For face `F`, price `P`, and `t` days to maturity:

| Yield | Formula |
|-------|---------|
| Bank discount (BDY) | `(F−P)/F · 360/t` |
| Holding-period (HPY) | `(F−P)/P` |
| Money-market (MMY) | `HPY · 360/t` |
| Bond-equivalent (BEY) | `HPY · 365/t` |
| Effective annual (EAY) | `(1+HPY)^(365/t) − 1` |

BDY *understates* the real return (it divides the gain by face, not price, and
uses a 360-day year); MMY and BEY correct for that and EAY compounds it — so for
the same bill, **BDY < MMY < BEY < EAY**.

## Use it

```bash
python cli.py --demo
python cli.py --face 100 --price 98 --days 90
python cli.py --face 100 --bdy 0.08 --days 90   # price implied by a discount yield
```

```python
from mmyields import all_yields, bank_discount_yield, price_from_discount

y = all_yields(face=100, price=98, days=90)
print(y.bank_discount, y.money_market, y.bond_equivalent, y.effective_annual)

price_from_discount(face=100, bdy=0.08, days=90)   # 98.0
```

## Tests

```bash
pytest -q
```

Pin each yield on the classic $98/$100/90-day bill, verify the
BDY < MMY < BEY < EAY ordering, the price↔discount round-trip, and that
converting a BDY to an MMY matches the direct calculation. Python
3.10 / 3.11 / 3.12. Stdlib only.

---

*Part of a fixed-income / money-markets portfolio by
[Ayon Dey](https://github.com/ayondey47). MIT licensed.*
