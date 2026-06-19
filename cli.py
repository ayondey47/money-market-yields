"""Money-market yields CLI.

    python cli.py --demo
    python cli.py --face 100 --price 98 --days 90
    python cli.py --face 100 --bdy 0.08 --days 90    # price from a discount yield
"""
from __future__ import annotations

import argparse

from mmyields import all_yields, price_from_discount


def _print(face, price, days):
    y = all_yields(face, price, days)
    print(f"=== Yields ({face} face, {price} price, {days} days) ===")
    print(f"  Bank discount yield:   {y.bank_discount:7.4%}")
    print(f"  Holding-period yield:  {y.holding_period:7.4%}")
    print(f"  Money-market yield:    {y.money_market:7.4%}")
    print(f"  Bond-equivalent yield: {y.bond_equivalent:7.4%}")
    print(f"  Effective annual yield:{y.effective_annual:7.4%}")
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Money-market yields for discount instruments")
    parser.add_argument("--face", type=float, default=100)
    parser.add_argument("--price", type=float)
    parser.add_argument("--bdy", type=float, help="bank discount yield -> price")
    parser.add_argument("--days", type=int)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        _print(100, 98, 90)
        return
    if args.bdy is not None and args.days:
        price = price_from_discount(args.face, args.bdy, args.days)
        print(f"price from BDY {args.bdy:.4%}: {price:.4f}")
        _print(args.face, price, args.days)
        return
    if args.price and args.days:
        _print(args.face, args.price, args.days)
        return
    parser.print_help()


if __name__ == "__main__":
    main()
