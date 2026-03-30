"""
CPM Calculator
==============
Calculate CPM (Cost Per Mille), total cost, or total impressions
for ad deals and brand partnerships.

Usage:
    python cpm_calculator.py cpm   --cost 500 --impressions 200000
    python cpm_calculator.py cost  --cpm 10.50 --impressions 200000
    python cpm_calculator.py imps  --cpm 10.50 --cost 500
"""

import argparse
import sys


def calc_cpm(cost: float, impressions: int) -> float:
    """CPM = (Cost / Impressions) * 1000"""
    if impressions <= 0:
        raise ValueError("Impressions must be greater than zero.")
    return (cost / impressions) * 1000


def calc_cost(cpm: float, impressions: int) -> float:
    """Cost = (CPM / 1000) * Impressions"""
    return (cpm / 1000) * impressions


def calc_impressions(cpm: float, cost: float) -> int:
    """Impressions = (Cost / CPM) * 1000"""
    if cpm <= 0:
        raise ValueError("CPM must be greater than zero.")
    return int((cost / cpm) * 1000)


def fmt_num(n: float) -> str:
    return f"{n:,.2f}"


def fmt_imps(n: int) -> str:
    return f"{n:,}"


def run_cpm(args: argparse.Namespace) -> None:
    result = calc_cpm(args.cost, args.impressions)
    print(f"\n  Cost:        ${fmt_num(args.cost)}")
    print(f"  Impressions: {fmt_imps(args.impressions)}")
    print(f"  ─────────────────────────")
    print(f"  CPM:         ${fmt_num(result)}\n")


def run_cost(args: argparse.Namespace) -> None:
    result = calc_cost(args.cpm, args.impressions)
    print(f"\n  CPM:         ${fmt_num(args.cpm)}")
    print(f"  Impressions: {fmt_imps(args.impressions)}")
    print(f"  ─────────────────────────")
    print(f"  Total Cost:  ${fmt_num(result)}\n")


def run_imps(args: argparse.Namespace) -> None:
    result = calc_impressions(args.cpm, args.cost)
    print(f"\n  CPM:         ${fmt_num(args.cpm)}")
    print(f"  Cost:        ${fmt_num(args.cost)}")
    print(f"  ─────────────────────────")
    print(f"  Impressions: {fmt_imps(result)}\n")


HELP = """
CPM Calculator — for evaluating ad deals and brand partnerships

Formulas:
  CPM         = (Cost / Impressions) × 1000
  Cost        = (CPM / 1000) × Impressions
  Impressions = (Cost / CPM) × 1000

Commands:
  python cpm_calculator.py cpm  --cost 500 --impressions 200000
  python cpm_calculator.py cost --cpm 10.50 --impressions 200000
  python cpm_calculator.py imps --cpm 10.50 --cost 500
"""


def main() -> None:
    if len(sys.argv) < 2:
        print(HELP)
        sys.exit(0)

    mode = sys.argv[1]

    if mode == "cpm":
        parser = argparse.ArgumentParser(prog="cpm_calculator.py cpm")
        parser.add_argument("mode")
        parser.add_argument("--cost", type=float, required=True, help="Total ad spend ($)")
        parser.add_argument("--impressions", type=int, required=True, help="Total impressions")
        args = parser.parse_args()
        run_cpm(args)

    elif mode == "cost":
        parser = argparse.ArgumentParser(prog="cpm_calculator.py cost")
        parser.add_argument("mode")
        parser.add_argument("--cpm", type=float, required=True, help="CPM rate ($)")
        parser.add_argument("--impressions", type=int, required=True, help="Total impressions")
        args = parser.parse_args()
        run_cost(args)

    elif mode == "imps":
        parser = argparse.ArgumentParser(prog="cpm_calculator.py imps")
        parser.add_argument("mode")
        parser.add_argument("--cpm", type=float, required=True, help="CPM rate ($)")
        parser.add_argument("--cost", type=float, required=True, help="Total ad spend ($)")
        args = parser.parse_args()
        run_imps(args)

    else:
        print(HELP)
        sys.exit(1)


if __name__ == "__main__":
    main()
