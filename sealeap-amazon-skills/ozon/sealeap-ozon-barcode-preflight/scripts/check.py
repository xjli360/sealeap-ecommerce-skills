"""Local analysis of supplied data only. No account access or writes."""
import json
import sys
from pathlib import Path

from datetime import date

def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def text_field(row, name):
    value = row.get(name)
    require(isinstance(value, str) and value.strip(), name + " must be nonempty text")
    return value.strip()


def codes(row, field):
    values = row.get(field)
    require(isinstance(values, list), "missing " + field)
    require(all(isinstance(v, str) and v and v.strip() == v for v in values),
            "barcodes must be exact text including leading zeros")
    require(len(values) == len(set(values)), "repeated code within input set")
    return set(values)


def analyze(data):
    when = date.fromisoformat(text_field(data, "handover"))
    ref = data.get("mpstats_ref")
    if data.get("contract_checked") is not True or not isinstance(ref, str) or not ref.strip():
        return {"state": "HOLD", "reason": "need contract and MPstats evidence"}
    if when < date(2027, 2, 1):
        return {"state": "HOLD", "reason": "check earlier contract version"}
    warnings = codes(data, "platform_duplicates")
    covered = codes(data, "platform_checked")
    records = data.get("products")
    require(isinstance(records, list) and records, "no products")
    seen, owners, parsed = set(), {}, []
    for r in records:
        key = text_field(r, "item")
        mode = text_field(r, "mode")
        require(mode in {"FBO", "FBS"} and (key, mode) not in seen, "duplicate or invalid mode")
        seen.add((key, mode))
        card, labels = codes(r, "card"), codes(r, "scanned")
        for code in card | labels:
            owners.setdefault(code, set()).add(key)
        parsed.append((r, key, mode, card, labels))
    results = []
    for r, key, mode, card, labels in parsed:
        subject = labels if mode == "FBO" else card
        flags = []
        if r.get("marked_exception") is not False:
            flags.append("review_marking_exception")
        if not subject or r.get("scope_complete") is not True:
            flags.append("incomplete_scope")
        if subject - covered:
            flags.append("platform_coverage_unknown")
        if subject & warnings:
            flags.append("platform_conflict")
        if any(len(owners[x]) > 1 for x in subject):
            flags.append("multiple_local_items")
        if labels - card:
            flags.append("label_not_in_card")
        results.append({"item": key, "mode": mode, "issues": flags,
                        "card_alerts_outside_scope": sorted((card & warnings) - subject)})
    return {"state": "HOLD" if any(x["issues"] for x in results) else "SAMPLE_REVIEW",
            "items": results, "penalty_confirmed": False}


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
