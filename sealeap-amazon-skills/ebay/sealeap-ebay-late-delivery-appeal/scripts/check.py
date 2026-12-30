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
    ref = text_field(data, "case")
    today = date.fromisoformat(text_field(data, "as_of"))
    currency = text_field(data, "currency")
    path = data.get("resolution")
    require(path in ("platform", "seller", "payment", "unknown"), "unknown case kind")
    elapsed = None
    if path == "platform":
        closed = date.fromisoformat(text_field(data, "closed"))
        elapsed = (today - closed).days
        require(elapsed >= 0, "future closure")
        if elapsed > 30:
            state = "CHECK_EXPIRED"
        elif elapsed == 30:
            state = "CHECK_EXACT_DEADLINE_NOW"
        elif data.get("new_evidence") is True and data.get("case_eligible") is True:
            state = "REVIEW_APPEAL"
        else:
            state = "HOLD"
    else:
        state = "CHECK_OTHER_PROCESS"
    posted, pending = Decimal(0), Decimal(0)
    seen = set()
    require(isinstance(data.get("credits"), list), "expected an explicit list of credits")
    for line in data["credits"]:
        key = text_field(line, "ref")
        require(key not in seen and line.get("currency") == currency, "duplicate or currency mismatch")
        seen.add(key)
        amount = scalar(line, "amount", signed=True)
        require(line.get("stage") in {"posted", "pending"}, "unknown credit stage")
        if line["stage"] == "posted":
            posted += amount
        else:
            pending += amount
    return {"case": ref, "state": state, "days_since_closure": elapsed,
            "posted_fee_credit": posted, "pending_fee_credit": pending, "currency": currency}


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
