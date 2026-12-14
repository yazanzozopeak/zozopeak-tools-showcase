"""Compare quoted Samsung checkout totals, including what happens to the old phone."""
import argparse
from decimal import Decimal, InvalidOperation

def money(value):
    try:
        n = Decimal(value)
        if not n.is_finite() or not 0 <= n <= 10000000 or n.quantize(Decimal("0.01")) != n:
            raise ValueError
        return n
    except (InvalidOperation, ValueError):
        raise argparse.ArgumentTypeError("enter a non-negative amount with at most two decimal places") from None

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trade-final", type=money, required=True, help="Checkout total after accepted trade-in discount")
    p.add_argument("--coupon-final", type=money, required=True, help="Checkout total without trade-in, with coupon")
    p.add_argument("--resale-net", type=money, required=True, help="Cash from old phone after selling costs, or 0")
    args = p.parse_args()
    threshold = args.coupon_final - args.trade_final
    alternative = args.coupon_final - args.resale_net
    delta = args.trade_final - alternative
    print(f"Trade-in net: ${args.trade_final:.2f}")
    print(f"Coupon plus resale net: ${alternative:.2f}")
    print(f"Resale needed to tie: ${max(Decimal(0),threshold):.2f}")
    if delta == 0:
        print("Tie")
    else:
        print(f"{'Coupon plus resale' if delta > 0 else 'Trade-in'} cheaper by ${abs(delta):.2f}")

if __name__ == "__main__":
    main()
