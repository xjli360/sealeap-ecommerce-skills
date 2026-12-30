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


def _index(rows):
    require(isinstance(rows, list), "expected a list")
    indexed = {}
    for r in rows:
        k = (text_field(r, "object"), text_field(r, "field"))
        require(k not in indexed, "duplicate object/field")
        indexed[k] = r
    return indexed


def analyze(data):
    authorized = _index(data["approved"])
    draft = _index(data["preview"])
    require(draft, "empty preview")
    actual = _index(data["snapshot"])
    findings = []
    for key in sorted(draft.keys() | authorized.keys()):
        src, item, live = authorized.get(key), draft.get(key), actual.get(key)
        if not src:
            reason = "outside_approval"
        elif not item:
            reason = "approved_change_absent"
        elif not live:
            reason = "no_current_snapshot"
        elif text_field(src, "from_version") != text_field(live, "version"):
            reason = "version_changed"
        elif text_field(src, "from_version") != text_field(item, "from_version"):
            reason = "draft_version_mismatch"
        elif text_field(src, "value_ref") != text_field(item, "value_ref"):
            reason = "different_target"
        else:
            continue
        findings.append({"object": key[0], "field": key[1], "issue": reason})
    for gate in ("permission_checked", "side_effects_checked", "recovery_ready"):
        if data.get(gate) is not True:
            findings.append({"issue": gate})
    return {"state": "HOLD" if findings else "READY_FOR_HUMAN_REVIEW",
            "issues": findings, "writes": 0}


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
