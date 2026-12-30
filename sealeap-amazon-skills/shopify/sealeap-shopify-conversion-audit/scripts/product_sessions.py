"""Local analysis of supplied data only. No account access or writes."""
import json
import sys
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def text_field(row, name):
    value = row.get(name)
    require(isinstance(value, str) and value.strip(), name + " must be nonempty text")
    return value.strip()


def analyze(data):
    scope = text_field(data, "scope")
    events = data.get("events")
    require(isinstance(events, list) and events, "no matched events")
    rows = {}
    steps = ("view", "cart", "checkout", "purchase")
    for item in events:
        require(item.get("scope") == scope, "different filter or window")
        p, s, step = (text_field(item, field) for field in ("product", "session", "step"))
        require(step in steps, "unknown step")
        counts = rows.setdefault(p, {k: set() for k in steps})
        counts[step].add(s)
    results = {}
    for product, d in rows.items():
        views, carts = len(d["view"]), len(d["cart"])
        results[product] = {**{k: len(d[k]) for k in steps},
                            "add_without_observed_view": len(d["cart"] - d["view"]),
                            "cart_over_view": carts / views if views else None}
    return {"scope": scope, "products": results,
            "unique_observed_sessions": len({r["session"].strip() for r in events})}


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
