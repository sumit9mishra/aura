import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("write_summary.py")


class SummaryTests(unittest.TestCase):
    def test_acceptance_requires_pass_marker_and_zero_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidate = root / "candidate"
            (candidate / "build").mkdir(parents=True)
            artifact = candidate / "build" / "init"
            artifact.write_bytes(b"test-artifact")
            log = root / "run.log"
            log.write_text("AURA_CLOUDSHELL_ACCEPTANCE_PASS\n", encoding="utf-8")
            output = root / "summary.json"
            subprocess.run([sys.executable, str(SCRIPT), "--log", str(log), "--candidate", str(candidate), "--output", str(output), "--exit-code", "0"], check=True, capture_output=True, text=True)
            result = json.loads(output.read_text(encoding="utf-8"))
            self.assertTrue(result["acceptance_pass"])
            self.assertEqual(result["artifacts"][0]["sha256"], hashlib.sha256(b"test-artifact").hexdigest())

    def test_nonzero_process_exit_never_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidate = root / "candidate"
            candidate.mkdir()
            log = root / "run.log"
            log.write_text("AURA_CLOUDSHELL_ACCEPTANCE_PASS\n", encoding="utf-8")
            output = root / "summary.json"
            subprocess.run([sys.executable, str(SCRIPT), "--log", str(log), "--candidate", str(candidate), "--output", str(output), "--exit-code", "1"], check=True, capture_output=True, text=True)
            self.assertFalse(json.loads(output.read_text(encoding="utf-8"))["acceptance_pass"])


if __name__ == "__main__":
    unittest.main()
