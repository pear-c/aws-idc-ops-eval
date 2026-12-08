import json
from pathlib import Path
import subprocess
import sys
import unittest

from check import findings


class InventoryTests(unittest.TestCase):
    def test_healthy_resource_has_no_findings(self):
        self.assertEqual(findings([{
            "id": "sample", "environment": "aws", "backup": "current", "monitoring": "enabled",
        }]), [])

    def test_sample_flags_keep_environment_and_evidence(self):
        result = findings(json.loads(Path("inventory.json").read_text()))
        self.assertEqual([(row["environment"], row["check"]) for row in result], [
            ("aws", "backup"), ("idc", "monitoring"), ("idc", "backup"),
        ])
        self.assertEqual([row["status"] for row in result], ["stale", "disabled", "unknown"])

    def test_invalid_value_is_rejected(self):
        with self.assertRaises(ValueError):
            findings([{
                "id": "sample", "environment": "aws", "backup": "typo", "monitoring": "enabled",
            }])

    def test_cli_outputs_json(self):
        result = subprocess.run(
            [sys.executable, "check.py", "inventory.json"], capture_output=True, text=True, check=True,
        )
        self.assertEqual(len(json.loads(result.stdout)), 3)

    def test_cli_handles_missing_file(self):
        result = subprocess.run(
            [sys.executable, "check.py", "missing.json"], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
