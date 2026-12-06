"""Boundary checks for offline marketplace calculations introduced in December 2026."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

COLLECTION = Path(__file__).resolve().parent / "sealeap-amazon-skills"
DAILY = COLLECTION / "tiktokshop" / "sealeap-tiktokshop-gmvmax-testing"
PAY = COLLECTION / "shopify" / "sealeap-shopify-dual-provider-reconciliation"
EBAY = COLLECTION / "ebay" / "sealeap-ebay-sold-comps"


def execute(folder, script, data):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "input.json"
        path.write_text(json.dumps(data))
        return subprocess.run([sys.executable, folder / "scripts" / script, path], text=True, capture_output=True)


class MarketplaceCalculations(unittest.TestCase):
    def daily(self):
        return json.loads((DAILY / "references/input.example.json").read_text())

    def weekly(self):
        return json.loads((DAILY / "references/growth.example.json").read_text())

    def credit(self, data):
        ret = execute(DAILY, "roi_credit.py", data)
        self.assertEqual(ret.returncode, 0, ret.stderr)
        return json.loads(ret.stdout)

    def test_hour_weighting_and_order_gate(self):
        data = self.daily()
        self.assertEqual(self.credit(data)["estimated_credit"], "15.56")
        data["orders"] = 20
        self.assertEqual(self.credit(data)["status"], "order_threshold")

    def test_cross_day_and_unknown_eligibility(self):
        data = self.daily()
        data["hours"][0]["hour"] = "2026-11-19T10:00:00-08:00"
        self.assertEqual(execute(DAILY, "roi_credit.py", data).returncode, 2)
        self.assertIsNone(self.credit(self.daily() | {"eligibility": "unknown"})["estimated_credit"])

    def test_final_report_and_growth_investment(self):
        data = self.weekly()
        self.assertEqual(self.credit(data)["estimated_credit"], "100.00")
        self.assertEqual(self.credit(data | {"reported_final_roi": "4.5"})["status"], "roi_threshold")
        self.assertEqual(self.credit(data | {"growth_investment": "1800"})["estimated_credit"], "0.00")

    def test_duplicate_capture_and_cross_period_refund(self):
        data = json.loads((PAY / "references/input.example.json").read_text())
        ret = execute(PAY, "reconcile.py", data)
        self.assertEqual(ret.returncode, 0, ret.stderr)
        report = json.loads(ret.stdout)
        self.assertEqual(report["payouts"][0]["events_net"], "95.75")
        self.assertIsNone(report["payouts"][1]["bank_net"])
        self.assertEqual(report["refunds_to_review"], [])
        data["events"][-1]["provider"] = "Third"
        other = json.loads(execute(PAY, "reconcile.py", data).stdout)
        self.assertEqual(other["refunds_to_review"][0]["status"], "parent_not_matched_in_export")

    def test_conflicting_duplicate_fails(self):
        data = json.loads((PAY / "references/input.example.json").read_text())
        data["events"][2]["amount"] = "200"
        self.assertEqual(execute(PAY, "reconcile.py", data).returncode, 2)

    def test_supply_days_and_zero_sales(self):
        def days(sold):
            result = subprocess.run([sys.executable, EBAY / "scripts/supply_days.py",
                "--active-units", "32", "--sold-units", str(sold), "--window-days", "80"],
                capture_output=True, text=True, check=True)
            return json.loads(result.stdout)["supply_days"]
        self.assertEqual(days(4), "640.00")
        self.assertIsNone(days(0))


if __name__ == "__main__":
    unittest.main()
