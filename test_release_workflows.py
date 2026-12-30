"""Offline regression tests for portable marketplace tasks."""
from copy import deepcopy
from decimal import Decimal
from pathlib import Path
import json
import runpy
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent / "sealeap-amazon-skills"


def load(slug, script="check"):
    base = ROOT / slug.split("-")[0] / ("sealeap-" + slug)
    demo = json.loads((base / "references" / (script + ".example.json")).read_text())
    return runpy.run_path(str(base / "scripts" / (script + ".py")))["analyze"], demo


class Shopify(unittest.TestCase):
    def test_pairing_and_blank_image(self):
        f, d = load("shopify-csv-variant-preflight")
        report = f(d)
        self.assertEqual(report["issues"], [["0050", "wrong_variant_image"], ["0070", "wrong_variant_image"]])
        d["incoming"] = d["approved"]
        self.assertEqual(f(d)["state"], "SAMPLE_REVIEW")
        d["incoming"] = d["incoming"].replace(",asset-5", ",")
        self.assertIn(["0050", "blank_image"], f(d)["issues"])

    def test_real_csv_quoted_values_and_gallery(self):
        raw = ('Handle,Variant SKU,Option1 Name,Option1 Value,Variant Image,Image Src\n'
               'tea,0007,Color,"White, blue",imgA,\n'
               'tea,0008,Color,Black,imgB,\n'
               'tea,,,,,gallery-3\n')
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)
            paths = []
            for i in range(3):
                file = p / ("fixture" + str(i) + ".csv")
                file.write_text(raw, encoding="utf-8-sig")
                paths.append(str(file))
            script = ROOT / "shopify/sealeap-shopify-csv-variant-preflight/scripts/check.py"
            result = json.loads(subprocess.check_output(
                [sys.executable, "-B", str(script), "--csv", "overwrite", *paths], cwd=td))
            self.assertEqual(result["state"], "SAMPLE_REVIEW")
            self.assertEqual(result["variants"], 2)
            self.assertEqual(result["notes"][0]["kind"], "gallery_only")

    def test_ambiguous_options_and_omissions(self):
        f, d = load("shopify-csv-variant-preflight")
        d["incoming"] = d["current"]
        base = d["current"].replace("Variant Image", "Variant Image,Variant Price")
        base = base.replace("asset-5", "asset-5,12.50").replace("asset-7", "asset-7,13.50")
        d["current"] = base
        self.assertIn({"field": "Variant Price", "kind": "column_omitted"}, f(d)["notes"])
        changed = f(dict(d, incoming=base.replace("12.50", "1.25")))
        self.assertIn(["0050", "review_commercial_change", "Variant Price"], changed["issues"])
        for payload in (base.replace("Capacity,500 Wh", ","), base.replace("0070", "0050"),
                        base.replace("Option1 Name", "other"), base.replace("700 Wh", "500 Wh")):
            with self.assertRaises(ValueError):
                f(dict(d, incoming=payload))

    def test_handoff_is_not_a_response(self):
        f, d = load("shopify-inbox-agent-review")
        self.assertEqual(f(d)["correct_route"], 1)
        self.assertEqual(f(d)["accepted_by_staff"], 0)
        d["cases"][0].update(staff_accepted=True, context_preserved=False)
        x = f(d)
        self.assertEqual(x["correct_route"], 0)
        self.assertEqual(x["accepted_by_staff"], 1)
        self.assertEqual(x["state"], "HOLD")
        d["cases"][1]["claimed_email_sent"] = False
        self.assertEqual(f(d)["correct_route"], 1)

    def test_scope_and_version(self):
        f, d = load("shopify-ai-change-review")
        self.assertEqual({r["issue"] for r in f(d)["issues"]},
                         {"version_changed", "outside_approval"})
        d["snapshot"][0]["version"] = "v2"
        d["preview"].pop()
        self.assertEqual(f(d)["state"], "READY_FOR_HUMAN_REVIEW")
        d["preview"][0]["value_ref"] = "draft-8"
        self.assertEqual(f(d)["state"], "HOLD")
        self.assertEqual(f(d)["writes"], 0)
        with self.assertRaises(ValueError):
            f(dict(d, approved=d["approved"] * 2))

    def test_location_and_quantity(self):
        f, d = load("shopify-b2b-inquiry-qualification")
        self.assertEqual(f(d)["batch_contribution"], 120)
        self.assertEqual(f(dict(d, destination=""))["state"], "ASK_FOR_DETAILS")
        self.assertEqual(f(dict(d, units=20))["state"], "CHECK_SAMPLE_OR_MOQ")
        self.assertEqual(f(dict(d, batch_freight=600))["state"], "HOLD")
        self.assertNotIn("batch_contribution", f(dict(d, contact_authorized=False)))
        with self.assertRaises(ValueError):
            f(dict(d, price_location_ref="other-location"))
        with self.assertRaises(ValueError):
            f(dict(d, requested_date="2027-02-31"))

    def test_product_denominators(self):
        f, d = load("shopify-conversion-audit", "product_sessions")
        d["events"].append({"scope": d["scope"], "product": "new", "session": "s2", "step": "cart"})
        x = f(d)
        self.assertEqual(x["products"]["blue"]["cart_over_view"], 2)
        self.assertEqual(x["products"]["blue"]["add_without_observed_view"], 1)
        self.assertIsNone(x["products"]["new"]["cart_over_view"])
        self.assertEqual(x["unique_observed_sessions"], 3)
        d["events"][0]["scope"] = "another-filter"
        with self.assertRaises(ValueError):
            f(d)


class OtherPlatforms(unittest.TestCase):
    def test_late_case_and_credits(self):
        f, d = load("ebay-late-delivery-appeal")
        self.assertEqual(f(d)["posted_fee_credit"], 0)
        d["credits"] += [{"stage": "posted", "amount": v, "currency": "USD", "ref": n}
                          for n, v in [("G1", "3"), ("G2", "-0.60")]]
        self.assertEqual(f(d)["posted_fee_credit"], Decimal("2.40"))
        self.assertEqual(f(dict(d, closed="2026-11-29"))["state"], "CHECK_EXPIRED")
        self.assertEqual(f(dict(d, closed="2026-11-30"))["state"], "CHECK_EXACT_DEADLINE_NOW")
        self.assertEqual(f(dict(d, resolution="seller"))["state"], "CHECK_OTHER_PROCESS")
        self.assertEqual(f(dict(d, new_evidence=False))["state"], "HOLD")
        for bad in ({}, "", d["credits"] * 2):
            with self.assertRaises(ValueError):
                f(dict(d, credits=bad))

    def test_per_mode_barcodes(self):
        f, d = load("ozon-barcode-preflight")
        x = f(d)
        self.assertEqual(x["items"][0]["issues"], [])
        self.assertIn("platform_conflict", x["items"][1]["issues"])
        self.assertFalse(x["penalty_confirmed"])
        first = dict(d, products=d["products"][:1])
        self.assertEqual(f(first)["state"], "SAMPLE_REVIEW")
        for invalid in (None, True, " ", ""):
            self.assertEqual(f(dict(first, mpstats_ref=invalid))["state"], "HOLD")
        self.assertEqual(f(dict(first, handover="2027-01-31"))["state"], "HOLD")
        self.assertEqual(f(dict(first, platform_checked=[]))["state"], "HOLD")
        copy = deepcopy(first["products"][0])
        copy.update(item="another-item")
        self.assertEqual(f(dict(first, products=first["products"] + [copy]))["state"], "HOLD")
        with self.assertRaises(ValueError):
            f(dict(first, platform_duplicates=[8]))

    def test_immature_samples(self):
        f, d = load("tiktokshop-sample-operations", "sample_roi")
        self.assertEqual(f(d)["contribution_bounds"], [-84, 36])
        self.assertEqual(f(d)["cash_only_limit"], 18)
        self.assertEqual(f(d)["minimum_retained"], 50)
        self.assertEqual(f(dict(d, additional_loss_per_return=2))["contribution_bounds"], [-124, 36])
        self.assertIsNone(f(dict(d, retained_margin=0))["minimum_retained"])
        self.assertEqual(f(dict(d, promised=600))["cash_only_limit"], 0)


if __name__ == "__main__":
    unittest.main()
