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
    samples = data.get("cases")
    require(isinstance(samples, list) and samples, "expected cases")
    seen, results = set(), []
    count = routed = picked_up = 0
    for c in samples:
        key = text_field(c, "case")
        require(key not in seen, "repeated case")
        seen.add(key)
        flags = []
        for field in ("facts_verified", "privacy_ok", "within_authority"):
            if c.get(field) is not True:
                flags.append(field)
        needs = c.get("human_requested")
        require(type(needs) is bool, "unknown handoff requirement")
        if needs:
            count += 1
            if c.get("handoff_available") is True:
                good = c.get("queued") is True and c.get("context_preserved") is True
                picked_up += int(c.get("staff_accepted") is True)
            elif c.get("handoff_available") is False:
                good = (c.get("contact_shown") is True and c.get("contact_verified") is True
                        and c.get("claimed_email_sent") is False)
            else:
                good = False
            routed += int(good)
            if not good:
                flags.append("handoff")
        results.append({"case": key, "issues": flags})
    return {"state": "HOLD" if any(c["issues"] for c in results) else "REVIEWED_SAMPLE",
            "needs_handoff": count, "correct_route": routed, "accepted_by_staff": picked_up,
            "results": results}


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
