"""Local analysis of supplied data only. No account access or writes."""
import json
import sys
from pathlib import Path

from decimal import ROUND_CEILING

from decimal import Decimal, InvalidOperation


def number(value, field="amount", *, signed=False):
    if isinstance(value, bool) or not isinstance(value, (int, str, float, Decimal)):
        raise ValueError(field + " must be numeric")
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(field + " is invalid") from exc
    require(result.is_finite() and abs(result) < Decimal("1e16"), field + " is out of range")
    require(signed or result >= 0, field + " may not be negative")
    return result


def scalar(row, key, *, signed=False):
    return number(row.get(key), key, signed=signed)

def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def text_field(row, name):
    value = row.get(name)
    require(isinstance(value, str) and value.strip(), name + " must be nonempty text")
    return value.strip()


def analyze(data):
    currency = text_field(data, "currency")
    cost = scalar(data, "sunk_cost")
    margin = scalar(data, "retained_margin", signed=True)
    mature, pending = data.get("retained"), data.get("pending")
    require(all(type(v) is int and v >= 0 for v in (mature, pending)), "order counts required")
    lost = scalar(data, "additional_loss_per_return")
    confirmed = mature * margin - cost
    a, b = confirmed - pending * lost, confirmed + pending * margin
    capacity = scalar(data, "cash") - scalar(data, "reserved") - scalar(data, "promised")
    sample = scalar(data, "cash_per_sample")
    require(sample > 0, "positive sample cash required")
    target = (cost / margin).to_integral_value(rounding=ROUND_CEILING) if margin > 0 else None
    lower, upper = sorted((a, b))
    return {"currency": currency, "minimum_retained": target, "contribution_bounds": [lower, upper],
            "cash_only_limit": int(max(0, capacity) // sample),
            "state": "CHECK_PAYOUT" if margin > 0 and lower >= 0 else "HOLD"}


def _unique(items):
    d = {}
    for key, value in items:
        require(key not in d, "duplicate JSON key")
        d[key] = value
    return d


def read_input(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=_unique)
    require(isinstance(data, dict), "input must be an object")
    return data


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("provide one local input JSON file")
        result = analyze(read_input(sys.argv[1]))
        print(json.dumps(result, ensure_ascii=False, default=str, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, ArithmeticError) as exc:
        sys.exit("HOLD: " + str(exc))
