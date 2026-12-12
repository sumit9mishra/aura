from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_boot_ramdisk_precedence.py"
spec = importlib.util.spec_from_file_location("audit_boot_ramdisk_precedence", SCRIPT)
assert spec and spec.loader
audit = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = audit
spec.loader.exec_module(audit)

STOCK = ROOT / "Recovery" / "OOS14_Phase2_20261208" / "ota_reconstructed" / "boot.img"
VENDOR = ROOT / "Recovery" / "OOS14_Phase2_20261208" / "ota_reconstructed" / "vendor_boot.img"
ROOTED = (ROOT / "research files2" / "18_Phase4C_Root_and_Physical_Debian" / "artifacts"
          / "magisk_stock_patch_20261211T1136IST" / "magisk_patched-31100_Vynw0.img")
AURA_V04 = (ROOT / "research files" / "phase28a1-delivery" / "v04-prototype" / "artifacts"
            / "v0.4-unapproved-20261210T052927Z" / "aura-cph2411-oos14-640-boot-v0.4-UNAPPROVED.img")


class ExactRamdiskAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        parser = audit.load_vendor_parser()
        cls.stock = audit.inspect_boot(STOCK, parser)
        cls.rooted = audit.inspect_boot(ROOTED, parser)
        cls.aura = audit.inspect_boot(AURA_V04, parser)
        cls.vendor = audit.inspect_vendor(VENDOR, parser)

    def test_all_boot_images_use_the_exact_stock_kernel(self):
        expected = "ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f"
        self.assertEqual(self.stock["kernel_sha256"], expected)
        self.assertEqual(self.rooted["kernel_sha256"], expected)
        self.assertEqual(self.aura["kernel_sha256"], expected)

    def test_device_images_and_unapproved_candidate_are_v4_and_fit_partition_bound(self):
        for image in (self.stock, self.rooted, self.aura):
            self.assertEqual(image["header_version"], 4)
            self.assertEqual(image["page_size"], 4096)
            self.assertLessEqual(image["image_bytes"], 67_108_864)
        self.assertEqual(self.stock["signature_size"], 4096)
        self.assertEqual(self.rooted["signature_size"], 4096)
        self.assertEqual(self.aura["signature_size"], 0)

    def test_vendor_init_symlink_and_generic_aura_init_collision_are_explicit(self):
        self.assertEqual(self.vendor["table_count"], 1)
        self.assertEqual(len(self.vendor["fragments"]), 1)
        vendor_init = next(item for item in self.vendor["fragments"][0]["init_entries"]
                           if item["path"] == "init")
        aura_init = next(item for item in self.aura["init_entries"] if item["path"] == "init")
        self.assertEqual(vendor_init["type"], "symlink")
        self.assertEqual(vendor_init["target"], "/system/bin/init")
        self.assertEqual(aura_init["type"], "regular")
        self.assertEqual(aura_init["elf_machine"], 183)  # EM_AARCH64


if __name__ == "__main__":
    unittest.main(verbosity=2)
