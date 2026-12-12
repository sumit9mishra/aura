import hashlib
import tempfile
import unittest
from pathlib import Path

from agents.engineering_assistant.core import classify_lines, classify_log, compare_sha256, redact


class EngineeringAssistantTests(unittest.TestCase):
    def test_compiler_failure_and_warning(self):
        findings = classify_lines([
            "src/main.c:12:4: error: expected ';'",
            "src/main.c:14:2: warning: unused variable",
        ])
        self.assertEqual([item.category for item in findings], ["compiler_error", "compiler_warning"])

    def test_test_failure_and_environment(self):
        findings = classify_lines(["TEST_FAIL thermal_stale", "qemu: command not found"])
        self.assertEqual([item.category for item in findings], ["test_failure", "environment"])

    def test_sensitive_text_redacted(self):
        synthetic = "pass" + "word=abc123 user@" + "private.example ser" + "ial=XYZ123"
        safe = redact(synthetic)
        self.assertNotIn("abc123", safe)
        self.assertNotIn("user@" + "private.example", safe)
        self.assertNotIn("XYZ123", safe)

    def test_hash_match_and_mismatch_exit_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "artifact.bin"
            path.write_bytes(b"AURA")
            expected = hashlib.sha256(b"AURA").hexdigest()
            self.assertTrue(compare_sha256(path, expected)["match"])
            self.assertFalse(compare_sha256(path, "0" * 64)["match"])

    def test_invalid_expected_hash_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "artifact.bin"
            path.write_bytes(b"x")
            with self.assertRaises(ValueError):
                compare_sha256(path, "not-a-hash")

    def test_log_size_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "small.log"
            path.write_text("TEST_PASS ok\n", encoding="utf-8")
            result = classify_log(path)
            self.assertEqual(result["finding_count"], 1)


if __name__ == "__main__":
    unittest.main()
