"""Reference for the original finale's Office metric and rework roll-up."""
import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/hist-11-sector-report-rollup/0.1.0"
MINIMUM_GATES = {"lidar_coverage", "lidar_density_points_per_m2", "pavement_coverage"}


def rollup(source):
    by_sector = {report["sector"]: report for report in source["prepared_reports"]}
    metrics, reasons, areas = {}, [], []
    for sector in source["layout"]:
        report = by_sector[sector]
        for name, state, value in report["cloud"] + report["pavement"]:
            metrics.setdefault(name, []).append([name, sector, state, value])
        reasons.extend(report["reasons"])
        areas.extend(report["areas"])
    rows = []
    for name, options in metrics.items():
        direction = 1 if name in MINIMUM_GATES else -1

        def rank(row):
            value = row[3]
            return row[2] == "passed", value is not None, 0 if value is None else direction * value

        rows.append(min(options, key=rank))
    reasons.extend(source[key] for key in ("upload_metric_failure", "format_metric_failure")
                   if source[key] is not None)
    return {"metric_rows": rows, "reasons": list(dict.fromkeys(reasons)), "areas": areas}


class FinaleReportRollupTest(unittest.TestCase):
    def test_rollup_maintains_order_and_missing_results(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text())
        expected = json.loads((FIXTURE / "expected.json").read_text())
        self.assertEqual(rollup(inputs), expected)
        inputs["prepared_reports"].reverse()
        self.assertEqual(rollup(inputs), expected)

    def test_failed_report_takes_precedence_over_numerically_worse_pass(self):
        inputs = json.loads((FIXTURE / "inputs.json").read_text())
        # A synthetic prepared witness isolates status precedence from threshold calculation.
        inputs["prepared_reports"][0]["cloud"][0][2] = .01
        self.assertEqual(rollup(inputs)["metric_rows"][0], ["lidar_coverage", "serra", "failed", 0.87])
