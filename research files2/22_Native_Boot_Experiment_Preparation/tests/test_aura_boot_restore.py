from __future__ import annotations

import hashlib
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "aura_boot_restore.py"
spec = importlib.util.spec_from_file_location("aura_boot_restore", SCRIPT)
assert spec and spec.loader
aura = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = aura
spec.loader.exec_module(aura)


class FakeBackend:
    def __init__(self, flash_code=0, reboot_code=0, android=None, flash_output=None):
        self.events = []
        self.flash_code = flash_code
        self.reboot_code = reboot_code
        self.android = android
        self.flash_output = flash_output

    def flash(self, serial, target, image):
        self.events.append(("flash", serial, target, image))
        output = self.flash_output
        if output is None and self.flash_code == 0:
            output = "Sending 'boot_b' (65536 KB) OKAY [ 1.0s ]\nWriting 'boot_b' OKAY [ 0.2s ]"
        return aura.CommandResult(self.flash_code, stdout=output or "")

    def reboot(self, serial):
        self.events.append(("reboot", serial))
        return aura.CommandResult(self.reboot_code)

    def wait_android(self, serial, kind, timeout):
        self.events.append(("wait_android", serial, kind, timeout))
        return self.android


class RestoreGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.image = Path(self.temp.name) / "stock.img"
        self.image.write_bytes(b"abc")
        self.digest = hashlib.sha256(b"abc").hexdigest()
        self.image_spec = aura.ImageSpec("stock", self.image, self.digest, 3, "RESTORE STOCK BOOT_B")
        self.images_patch = patch.object(aura, "IMAGES", {"stock": self.image_spec})
        self.images_patch.start()
        self.addCleanup(self.images_patch.stop)
        self.props = {
            "model": "CPH2411",
            "product": "OP5566L1",
            "build": "CPH2411_14.0.0.640(EX01)",
            "slot": "_b",
            "boot_completed": "1",
        }
        self.ticket = aura.make_ticket(self.props, "serial-123", "stock", self.digest)
        self.fastboot = aura.FastbootSnapshot(
            "serial-123", "k6895v1_64", "b", "yes", "no", 3
        )
        self.android_ok = {
            "model": "CPH2411", "product": "OP5566L1",
            "build": "CPH2411_14.0.0.640(EX01)", "slot": "_b",
            "boot_completed": "1", "selinux": "Enforcing",
        }

    def test_android_preflight_rejects_wrong_device(self):
        bad = dict(self.props, model="CPH2423")
        with self.assertRaisesRegex(aura.GateError, "model"):
            aura.validate_android_preflight(bad)

    def test_android_preflight_rejects_wrong_slot(self):
        bad = dict(self.props, slot="_a")
        with self.assertRaisesRegex(aura.GateError, "slot"):
            aura.validate_android_preflight(bad)

    def test_image_hash_mismatch_is_rejected(self):
        self.image.write_bytes(b"xyz")
        with self.assertRaisesRegex(aura.GateError, "SHA-256 mismatch"):
            aura.verify_image(self.image_spec)

    def test_multiple_devices_are_rejected(self):
        with self.assertRaisesRegex(aura.GateError, "exactly one"):
            aura.parse_devices("List of devices attached\none\tdevice\ntwo\tdevice\n", "device")

    def test_disconnect_is_rejected(self):
        with self.assertRaisesRegex(aura.GateError, "no fastboot device"):
            aura.parse_devices("", "fastboot")

    def test_wrong_fastboot_device_and_slot_are_rejected(self):
        wrong_product = aura.FastbootSnapshot("serial-123", "other", "b", "yes", "no", 3)
        with self.assertRaisesRegex(aura.GateError, "product"):
            aura.validate_fastboot(wrong_product, self.ticket)
        wrong_serial = aura.FastbootSnapshot("different", "k6895v1_64", "b", "yes", "no", 3)
        with self.assertRaisesRegex(aura.GateError, "differs"):
            aura.validate_fastboot(wrong_serial, self.ticket)
        wrong_slot = aura.FastbootSnapshot("serial-123", "k6895v1_64", "a", "yes", "no", 3)
        with self.assertRaisesRegex(aura.GateError, "current-slot"):
            aura.validate_fastboot(wrong_slot, self.ticket)

    def test_command_timeout_fails_closed(self):
        backend = aura.RealBackend()
        with patch.object(aura.subprocess, "run", side_effect=subprocess.TimeoutExpired("fastboot", 1)):
            with self.assertRaisesRegex(aura.GateError, "timed out"):
                backend._run(["fastboot", "getvar", "product"], timeout=1)
        self.assertIn("RESULT=TIMEOUT", backend.history[0])

    def test_post_reboot_wait_tolerates_transient_empty_adb_then_verifies_rooted_android(self):
        backend = aura.RealBackend()
        with patch.object(aura.RealBackend, "adb_devices", side_effect=[
                aura.GateError("no device device connected"), [("serial-123", "device")]]), \
             patch.object(aura.RealBackend, "adb_get", side_effect=lambda _s, prop: {
                 "ro.product.model": "CPH2411",
                 "ro.product.device": "OP5566L1",
                 "ro.build.display.id": "CPH2411_14.0.0.640(EX01)",
                 "ro.boot.slot_suffix": "_b",
                 "sys.boot_completed": "1",
             }[prop]), \
             patch.object(aura.RealBackend, "_adb_shell_one", side_effect=["Enforcing", "uid=0(root) context=u:r:magisk:s0"]), \
             patch.object(aura.time, "sleep", return_value=None):
            result = backend.wait_android("serial-123", "rooted", timeout=5)
        self.assertEqual(result["model"], "CPH2411")
        self.assertEqual(result["selinux"], "Enforcing")
        self.assertIn("uid=0(root)", result["su_id"])

    def test_post_reboot_wait_does_not_tolerate_unauthorized_adb(self):
        backend = aura.RealBackend()
        with patch.object(aura.RealBackend, "adb_devices", side_effect=aura.GateError(
                "device state is unauthorized, expected device")):
            with self.assertRaisesRegex(aura.GateError, "unauthorized"):
                backend.wait_android("serial-123", "rooted", timeout=5)

    def test_fastboot_partition_size_accepts_implicit_hex_as_aosp_specifies(self):
        values = {
            "product": "k6895v1_64",
            "current-slot": "b",
            "unlocked": "yes",
            "is-userspace": "no",
            "partition-size:boot_b": "4000000",
        }
        backend = aura.RealBackend()
        with patch.object(aura.RealBackend, "fastboot_getvar", side_effect=lambda _s, name: values[name]):
            snapshot = backend.snapshot_fastboot("serial-123")
        self.assertEqual(snapshot.boot_b_size, 0x04000000)

    def test_fastboot_partition_size_accepts_explicit_hex_and_rejects_invalid(self):
        values = {
            "product": "k6895v1_64",
            "current-slot": "b",
            "unlocked": "yes",
            "is-userspace": "no",
            "partition-size:boot_b": "0x04000000",
        }
        backend = aura.RealBackend()
        with patch.object(aura.RealBackend, "fastboot_getvar", side_effect=lambda _s, name: values[name]):
            self.assertEqual(backend.snapshot_fastboot("serial-123").boot_b_size, 0x04000000)
            values["partition-size:boot_b"] = "not-a-size"
            with self.assertRaisesRegex(aura.GateError, "not a parseable integer"):
                backend.snapshot_fastboot("serial-123")

    def test_host_command_log_redacts_serial_and_device_enumeration(self):
        backend = aura.RealBackend()
        with patch.object(aura.subprocess, "run", return_value=subprocess.CompletedProcess(
                ["fastboot"], 0, stdout="SERIAL-SECRET\tfastboot\n", stderr="")):
            result = backend._run(["fastboot", "-s", "SERIAL-SECRET", "devices"])
        self.assertEqual(result.stdout, "SERIAL-SECRET\tfastboot\n")
        self.assertNotIn("SERIAL-SECRET", backend.history[0])
        self.assertIn("<device serials omitted>", backend.history[0])

    def test_default_dry_run_never_mutates(self):
        backend = FakeBackend(android=self.android_ok)
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=False)
        self.assertEqual(result.status, "DRY_RUN")
        self.assertEqual(backend.events, [])

    def test_flash_failure_stops_without_reboot(self):
        backend = FakeBackend(flash_code=1, android=self.android_ok)
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=True, confirmation="RESTORE STOCK BOOT_B")
        self.assertEqual(result.status, "FLASH_FAILED_STOP")
        self.assertEqual([event[0] for event in backend.events], ["flash"])

    def test_optional_fastboot_fetch_error_does_not_hide_successful_boot_b_write(self):
        output = ("Fetching super FAILED (remote: unknown command)\n"
                  "Sending 'boot_b' (65536 KB) OKAY [ 1.5s ]\n"
                  "Writing 'boot_b' OKAY [ 0.3s ]")
        backend = FakeBackend(android=self.android_ok, flash_output=output)
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=True, confirmation="RESTORE STOCK BOOT_B")
        self.assertEqual(result.status, "RESTORE_VERIFIED")

    def test_zero_exit_without_explicit_write_okay_does_not_reboot(self):
        backend = FakeBackend(android=self.android_ok,
                              flash_output="Sending 'boot_b' OKAY\nWriting 'boot_b' FAILED")
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=True, confirmation="RESTORE STOCK BOOT_B")
        self.assertEqual(result.status, "FLASH_OUTCOME_UNKNOWN_STOP")
        self.assertEqual([event[0] for event in backend.events], ["flash"])

    def test_flash_timeout_is_ambiguous_and_stops_without_reboot(self):
        class TimeoutBackend(FakeBackend):
            def flash(self, serial, target, image):
                self.events.append(("flash", serial, target, image))
                raise aura.GateError("command timed out")

        backend = TimeoutBackend(android=self.android_ok)
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=True, confirmation="RESTORE STOCK BOOT_B")
        self.assertEqual(result.status, "FLASH_OUTCOME_UNKNOWN_STOP")
        self.assertEqual([event[0] for event in backend.events], ["flash"])

    def test_successful_flash_but_failed_android_startup_does_not_retry_write(self):
        backend = FakeBackend(android=None)
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=True, confirmation="RESTORE STOCK BOOT_B",
                                  android_timeout=1)
        self.assertEqual(result.status, "ANDROID_STARTUP_UNVERIFIED")
        self.assertEqual([event[0] for event in backend.events], ["flash", "reboot", "wait_android"])

    def test_verified_stock_restore_path(self):
        backend = FakeBackend(android=self.android_ok)
        result = aura.run_restore("stock", self.ticket, self.fastboot, self.image,
                                  backend, execute=True, confirmation="RESTORE STOCK BOOT_B")
        self.assertEqual(result.status, "RESTORE_VERIFIED")
        self.assertEqual([event[0] for event in backend.events], ["flash", "reboot", "wait_android"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
