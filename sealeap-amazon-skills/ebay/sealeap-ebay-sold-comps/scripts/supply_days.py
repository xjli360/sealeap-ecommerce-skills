"""Estimate market supply days for comparable active and sold units."""
import argparse
import json
from decimal import Decimal


def estimate(active_units, sold_units, window_days):
    if any(type(v) is not int for v in (active_units, sold_units, window_days)):
        raise ValueError("Use integer unit counts and whole observation days")
    if min(active_units, sold_units) < 0 or window_days <= 0:
        raise ValueError("Counts must be nonnegative and the observation window positive")
    if sold_units == 0:
        return {"status": "no_observed_sales", "supply_days": None}
    days = Decimal(active_units) * window_days / sold_units
    return {"status": "constant_rate_scenario", "supply_days": str(days.quantize(Decimal("0.01")))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--active-units", type=int, required=True)
    parser.add_argument("--sold-units", type=int, required=True)
    parser.add_argument("--window-days", type=int, required=True)
    args = parser.parse_args()
    try:
        result = estimate(args.active_units, args.sold_units, args.window_days)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result))
