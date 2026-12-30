"""Local analysis of supplied data only. No account access or writes."""
import json
import sys
from pathlib import Path

import csv
import io

def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def text_field(row, name):
    value = row.get(name)
    require(isinstance(value, str) and value.strip(), name + " must be nonempty text")
    return value.strip()


def read_rows(raw, name):
    require(isinstance(raw, str) and raw.strip(), "empty CSV")
    data = csv.reader(io.StringIO(raw.lstrip("\ufeff"), newline=""), strict=True)
    header = [v.strip() for v in next(data)]
    require(all(header) and len(header) == len(set(header)), "empty or duplicate column")
    require("Handle" in header and "Variant SKU" in header, "need Handle and Variant SKU mapping")
    require("Variant Image" in header or name == "incoming", "need authoritative image field")
    for i in (1, 2, 3):
        cols = [f"Option{i} Name", f"Option{i} Value"]
        require((cols[0] in header) == (cols[1] in header), "partial option columns")
    rows, flags, skus, combos = {}, [], set(), set()
    option_names, lengths = {}, {}
    for values in data:
        if not any(v.strip() for v in values):
            continue
        require(len(values) == len(header), "ragged CSV row")
        row = dict(zip(header, (value.strip() for value in values)))
        h, sku = row["Handle"], row["Variant SKU"]
        require(h, "missing Handle")
        if not sku:
            ancillary = {"Handle", "Image Src", "Image Position", "Image Alt Text"}
            if row.get("Image Src") and not any(v for k, v in row.items() if k not in ancillary):
                flags.append({"row": data.line_num, "handle": h, "kind": "gallery_only"})
                continue
            raise ValueError("blank SKU on a row that may represent a variant")
        opts = []
        for i in (1, 2, 3):
            key = f"Option{i} Name"
            val = row.get(f"Option{i} Value", "")
            opt = row.get(key, "")
            if opt:
                require((h, i) not in option_names or option_names[h, i] == opt,
                        "inconsistent option name for handle")
                option_names[h, i] = opt
            if val:
                label = option_names.get((h, i))
                require(label and i == len(opts)+1, "option label or preceding value missing")
                opts.append((label, val))
            elif opt or (h, i) in option_names:
                raise ValueError("missing option value")
        require(lengths.setdefault(h, len(opts)) == len(opts),
                "inconsistent option count for handle")
        require(len({n for n, v in opts}) == len(opts), "duplicate option labels")
        combo = (h, tuple(opts))
        key = (h, sku, tuple(opts))
        require(sku not in skus and combo not in combos, "ambiguous SKU or options")
        skus.add(sku)
        combos.add(combo)
        rows[key] = row
    require(rows, "no variant rows")
    handles = {key[0] for key in rows}
    require(all(x["handle"] in handles for x in flags), "gallery row without matching product")
    return header, rows, flags


def analyze(data):
    roles = ("current", "incoming", "approved")
    parsed = {k: read_rows(data[k], k) for k in roles}
    old_header, current, _ = parsed["current"]
    headers, incoming, notices = parsed["incoming"]
    _, approved, _ = parsed["approved"]
    require(data.get("mode") in {"overwrite", "new"}, "confirm import mode")
    findings = []
    omitted = [f for f in old_header if f not in headers]
    for field in omitted:
        notices.append({"field": field, "kind": "column_omitted"})
    if any(f.startswith("Option") for f in omitted):
        findings.append(["*", "option_columns_omitted"])
    for key, row in incoming.items():
        handle, sku, _ = key
        old = current.get(key)
        fact = approved.get(key)
        if data["mode"] == "new" and any(k[0] == handle for k in current):
            findings.append([sku, "existing_handle_in_new_batch"])
        if old is None:
            findings.append([sku, "added_or_rekeyed"])
        if fact is None or not fact.get("Variant Image"):
            findings.append([sku, "no_verified_binding"])
            continue
        if "Variant Image" not in headers:
            notices.append({"sku": sku, "kind": "image_column_omitted"})
            image = old.get("Variant Image") if old else None
        else:
            image = row["Variant Image"]
        if not image or image != fact["Variant Image"]:
            findings.append([sku, "blank_image" if not image else "wrong_variant_image"])
        if old and data["mode"] == "overwrite":
            for field in headers:
                if old.get(field) and not row.get(field) and field != "Variant Image":
                    findings.append([sku, "possible_clear", field])
                elif field in old and old[field] != row[field]:
                    notices.append({"sku": sku, "field": field, "kind": "changed_value"})
                    if any(tag in field.lower() for tag in ("price", "cost", "quantity")):
                        findings.append([sku, "review_commercial_change", field])
                elif field not in old and row[field]:
                    notices.append({"sku": sku, "field": field, "kind": "additional_field"})
    targets = {k[0] for k in incoming}
    for key in current.keys() - incoming.keys():
        if data["mode"] == "overwrite" and key[0] in targets:
            findings.append([key[1], "absent_from_incoming_recheck_options"])
    for key in approved.keys() - incoming.keys():
        if key[0] in targets:
            findings.append([key[1], "missing_approved_variant"])
    return {"state": "HOLD" if findings else "SAMPLE_REVIEW", "variants": len(incoming),
            "issues": sorted(findings), "notes": notices}


def from_files(mode, base, incoming, approved):
    def load(filename):
        return Path(filename).read_text(encoding="utf-8-sig")
    return {"mode": mode, "current": load(base), "incoming": load(incoming),
            "approved": load(approved)}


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
        if len(sys.argv) == 6 and sys.argv[1] == "--csv":
            payload = from_files(*sys.argv[2:])
        elif len(sys.argv) == 2:
            payload = read_input(sys.argv[1])
        else:
            raise ValueError("provide one local input JSON file")
        result = analyze(payload)
        print(json.dumps(result, ensure_ascii=False, default=str, indent=2, allow_nan=False))
    except (OSError, csv.Error, ValueError, TypeError, KeyError, AttributeError, ArithmeticError) as exc:
        sys.exit("HOLD: " + str(exc))
