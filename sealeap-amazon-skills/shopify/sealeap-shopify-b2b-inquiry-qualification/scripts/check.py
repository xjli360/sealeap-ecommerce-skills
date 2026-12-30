"""Local analysis of supplied data only. No account access or writes."""
import json
import sys
from pathlib import Path

from datetime import date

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
    missing = [k for k in ("product", "spec", "destination", "requested_date")
               if not isinstance(data.get(k), str) or not data[k].strip()]
    qty = data.get("units")
    if type(qty) is not int or qty <= 0:
        missing.append("units")
    if missing:
        return {"state": "ASK_FOR_DETAILS", "missing": missing}
    if date.fromisoformat(data["requested_date"]).isoformat() != data["requested_date"]:
        raise ValueError("use YYYY-MM-DD for requested_date")
    gates = ("contact_authorized", "location_verified", "catalog_checked", "terms_checked",
             "lead_time_confirmed")
    pending = [k for k in gates if data.get(k) is not True]
    if pending:
        return {"state": "HOLD", "missing": pending}
    place = text_field(data, "location_ref")
    require(data.get("price_location_ref") == place, "wrong price list location")
    require(text_field(data, "currency") == text_field(data, "cost_currency"), "mixed currencies")
    moq = data["moq"]
    require(type(moq) is int and moq >= 1, "invalid MOQ")
    if qty < moq:
        return {"state": "CHECK_SAMPLE_OR_MOQ"}
    contribution = (qty * (scalar(data, "net_price") - scalar(data, "unit_cost"))
                    - scalar(data, "batch_freight") - scalar(data, "other_costs"))
    return {"state": "DRAFT_REVIEW" if contribution >= scalar(data, "minimum") else "HOLD",
            "batch_contribution": contribution, "sent": False}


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
