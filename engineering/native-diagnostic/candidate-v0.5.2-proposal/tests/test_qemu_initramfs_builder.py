#!/usr/bin/env python3
"""Structural tests for the generated deterministic CPIO initramfs fixtures."""
from __future__ import annotations

import gzip
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse_newc(data: bytes) -> dict[str, tuple[int, bytes, int, int]]:
    entries: dict[str, tuple[int, bytes, int, int]] = {}
    offset = 0
    while True:
        header = data[offset:offset + 110]
        if len(header) != 110 or header[:6] != b"070701":
            raise AssertionError(f"bad newc header at offset {offset}")
        values = [int(header[6 + index * 8:14 + index * 8], 16)
                  for index in range(13)]
        mode = values[1]
        file_size = values[6]
        rdevmajor, rdevminor = values[9], values[10]
        name_size = values[11]
        offset += 110
        name_bytes = data[offset:offset + name_size]
        if len(name_bytes) != name_size or not name_bytes.endswith(b"\0"):
            raise AssertionError("bad newc name")
        name = name_bytes[:-1].decode("ascii")
        offset += name_size
        offset += (-offset) % 4
        payload = data[offset:offset + file_size]
        if len(payload) != file_size:
            raise AssertionError(f"short payload: {name}")
        offset += file_size
        offset += (-offset) % 4
        if name == "TRAILER!!!":
            if offset != len(data):
                raise AssertionError("trailing bytes after CPIO trailer")
            return entries
        entries[name] = (mode, payload, rdevmajor, rdevminor)


def main() -> int:
    fixture = ROOT / "config" / "thermal.conf.qemu-only"
    with tempfile.TemporaryDirectory(prefix="aura-newc-test-") as tmp:
        temp = Path(tmp)
        init = temp / "init"
        init.write_bytes(b"synthetic-static-arm64-init-test-double")
        outputs: dict[str, bytes] = {}
        scenarios = ("healthy", "overheat", "missing-temp", "bad-policy", "abort",
                    "startup-delay", "signal-abort", "poweroff-fail")
        for scenario in scenarios:
            archive = temp / f"{scenario}.cpio.gz"
            subprocess.run([
                sys.executable, str(ROOT / "scripts" / "build_qemu_initramfs.py"),
                "--init", str(init), "--policy", str(fixture),
                "--scenario", scenario, "--output", str(archive),
            ], check=True, cwd=ROOT, capture_output=True, text=True)
            outputs[scenario] = archive.read_bytes()
            entries = parse_newc(gzip.decompress(outputs[scenario]))
            assert entries["init"][1] == init.read_bytes()
            assert entries["dev/console"][2:] == (5, 1)
            assert entries["dev/null"][2:] == (1, 3)
            if scenario == "missing-temp":
                assert "tests/sys/class/thermal/thermal_zone0/temp" not in entries
            elif scenario == "overheat":
                assert entries["tests/sys/class/thermal/thermal_zone0/temp"][1] == b"96000\n"
            else:
                assert entries["tests/sys/class/thermal/thermal_zone0/temp"][1] == b"42000\n"
            if scenario == "bad-policy":
                assert b"board_limits_validated=0\n" in entries["etc/aura/thermal.conf"][1]
        repeated = temp / "healthy-repeat.cpio.gz"
        subprocess.run([
            sys.executable, str(ROOT / "scripts" / "build_qemu_initramfs.py"),
            "--init", str(init), "--policy", str(fixture),
            "--scenario", "healthy", "--output", str(repeated),
        ], check=True, cwd=ROOT, capture_output=True, text=True)
        assert outputs["healthy"] == repeated.read_bytes()
    print("INITRAMFS_TEST_PASS scenarios=8 deterministic=1 cpio=newc")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
