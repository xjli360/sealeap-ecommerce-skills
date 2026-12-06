"""Reconcile normalized dual-provider transaction events and payout statements by currency."""
import argparse
import json
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

ZERO = Decimal(0)
DEBITS = {"refund", "withheld_fee", "chargeback"}
NONCASH = {"failed", "authorization", "void"}
KINDS = DEBITS | NONCASH | {"capture", "adjustment"}


def text_value(row, key):
    value = row[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing {key}")
    return value.strip()


def number(value):
    n = Decimal(str(value))
    if not n.is_finite():
        raise ValueError("Amounts must be finite")
    return n


def net_amount(kind, amount):
    if kind != "adjustment" and amount < 0:
        raise ValueError("Use unsigned amounts except for adjustments")
    if kind in NONCASH:
        return ZERO
    return -amount if kind in DEBITS else amount


def run(data):
    batches = {}
    for row in data["payouts"]:
        key = tuple(text_value(row, k) for k in ("provider", "currency", "payout_id"))
        if key in batches:
            raise ValueError(f"Duplicate statement for {key}")
        batches[key] = {k: number(row[k]) if row.get(k) is not None else None for k in ("statement_net", "bank_net")}
    events, totals, unallocated = {}, defaultdict(lambda: ZERO), []
    captures = defaultdict(set)
    capture_keys = set()
    refunds = []
    for row in data["events"]:
        provider, event_id, currency, kind = (text_value(row, key) for key in ("provider", "event_id", "currency", "kind"))
        if kind not in KINDS:
            raise ValueError(f"Unsupported event kind: {kind}")
        amount = number(row["amount"])
        delta = net_amount(kind, amount)
        payout = row.get("payout_id")
        order = row.get("order")
        if payout is not None and (not isinstance(payout, str) or not payout.strip()):
            raise ValueError("Use a nonempty payout ID or null")
        if kind in {"capture", "refund"} and (not isinstance(order, str) or not order.strip()):
            raise ValueError("Captures and refunds require an order reference")
        key = (provider, event_id)
        parent = row.get("parent_capture_event_id")
        value = (currency, kind, amount, payout, order, parent)
        if key in events:
            if events[key] != value:
                raise ValueError(f"Conflicting duplicate event: {provider}, {event_id}")
            continue
        events[key] = value
        if kind == "capture":
            captures[order, currency].add(provider)
            capture_keys.add((provider, currency, order, event_id))
        if kind == "refund":
            refunds.append((provider, currency, order, event_id, parent))
        if kind in NONCASH:
            continue
        if payout is None:
            unallocated.append({"provider": provider, "currency": currency, "event_id": event_id, "net": str(delta)})
            continue
        batch = (provider, currency, payout)
        totals[batch] += delta

    output = []
    for key in sorted(batches.keys() | totals.keys()):
        statement = batches.get(key, {})
        calculated = totals.get(key)
        declared = statement.get("statement_net")
        bank = statement.get("bank_net")
        output.append({
            "provider": key[0], "currency": key[1], "payout_id": key[2],
            "events_net": str(calculated) if calculated is not None else None,
            "statement_net": str(declared) if declared is not None else None,
            "bank_net": str(bank) if bank is not None else None,
            "statement_minus_events": str(declared - calculated) if declared is not None and calculated is not None else None,
            "bank_minus_statement": str(bank - declared) if bank is not None and declared is not None else None,
        })
    refund_review = []
    for provider, currency, order, event_id, parent in refunds:
        if not parent or (provider, currency, order, parent) not in capture_keys:
            refund_review.append({"provider": provider, "currency": currency, "order": order,
                                  "event_id": event_id, "parent_capture_event_id": parent,
                                  "status": "missing_parent_reference" if not parent else "parent_not_matched_in_export"})
    return {"payouts": output, "unallocated": unallocated, "refunds_to_review": refund_review,
            "cross_provider_captures_to_review": [{"order": k[0], "currency": k[1], "providers": sorted(ps)}
                                                  for k, ps in captures.items() if len(ps) > 1]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text())
        if not isinstance(data["events"], list) or not isinstance(data["payouts"], list):
            raise ValueError("events and payouts must be arrays")
        print(json.dumps(run(data), indent=2, ensure_ascii=False))
    except (OSError, KeyError, TypeError, ValueError, InvalidOperation, AttributeError) as error:
        parser.exit(2, f"Input error: {error}\n")
