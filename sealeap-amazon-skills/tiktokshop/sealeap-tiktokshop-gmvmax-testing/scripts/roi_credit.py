"""Estimate GMV Max credit for one account-currency window, after checking eligibility."""
import argparse
import json
from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo

ZERO = Decimal(0)


def amount(v, name, positive=False):
    n = Decimal(str(v))
    if not n.is_finite() or n < 0 or (positive and n == 0):
        raise ValueError(f"Invalid {name}")
    return n


def calculate(row):
    if row["mode"] not in {"daily", "growth_7d"}:
        raise ValueError("mode must be daily or growth_7d")
    if any(not isinstance(row[k], str) or not row[k].strip() for k in ("currency", "account_timezone", "campaign_id")):
        raise ValueError("Provide currency, campaign and account timezone")
    if row["eligibility"] not in {"confirmed", "ineligible", "unknown"}:
        raise ValueError("Specify the dashboard and event-history eligibility result")
    if type(row["window_complete"]) is not bool:
        raise ValueError("window_complete must be boolean")
    if row["eligibility"] == "ineligible":
        return {"status": "ineligible", "estimated_credit": "0"}
    if not row["window_complete"] or row["eligibility"] == "unknown":
        return {"status": "pending", "estimated_credit": None}
    spend = amount(row["spend"], "eligible spend")
    if not spend:
        return {"status": "no_spend", "estimated_credit": "0"}
    if row["mode"] == "daily":
        if type(row["orders"]) is not int or row["orders"] < 0:
            raise ValueError("orders must be a nonnegative integer")
        if row["orders"] <= 20:
            return {"status": "order_threshold", "estimated_credit": "0"}
        hours = row["hours"]
        if not isinstance(hours, list) or not hours:
            raise ValueError("Provide one non-overlapping row per account-local hour")
        account_zone = ZoneInfo(row["account_timezone"])
        day = date.fromisoformat(row["window_date"])
        keys = set()
        for hour in hours:
            stamp = datetime.fromisoformat(hour["hour"])
            if stamp.utcoffset() is None:
                raise ValueError("Each hour needs an explicit UTC offset")
            local = stamp.astimezone(account_zone)
            key = stamp.astimezone(timezone.utc)
            if local.date() != day or local.minute or local.second or local.microsecond or key in keys:
                raise ValueError("Use unique account-local whole-hour buckets for one reporting day")
            keys.add(key)
        gmv = sum(amount(h["gmv"], "hour GMV") for h in hours)
        weighted = sum(amount(h["gmv"], "hour GMV") / amount(h["lowest_target"], "hour target", True) for h in hours)
        if not weighted:
            return {"status": "daily_target_unresolved", "estimated_credit": None}
        target = gmv / weighted
        exploration = ZERO
        observed_roi = gmv / spend
    else:
        gmv = amount(row["gmv"], "7-day GMV")
        target = amount(row["target"], "7-day target", True)
        exploration = amount(row["growth_investment"], "selected Growth Investment")
        observed_roi = amount(row["reported_final_roi"], "final ROI from 7-day report")
    if observed_roi >= target * Decimal("0.9"):
        return {"status": "roi_threshold", "estimated_credit": "0"}
    credit = max(ZERO, spend - gmv / (target * Decimal("0.9")) - exploration)
    digits = row.get("display_decimals", 2)
    if type(digits) is not int or not 0 <= digits <= 6:
        raise ValueError("display_decimals must be an integer between 0 and 6")
    return {"status": "estimate_only", "currency": row["currency"], "effective_target": str(target),
            "unrounded_estimate": str(credit),
            "estimated_credit": str(credit.quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)),
            "posted_credit": None}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = calculate(json.loads(args.input.read_text()))
    except (OSError, KeyError, TypeError, ValueError, InvalidOperation) as error:
        parser.exit(2, f"Input error: {error}\n")
    print(json.dumps(result, indent=2))
