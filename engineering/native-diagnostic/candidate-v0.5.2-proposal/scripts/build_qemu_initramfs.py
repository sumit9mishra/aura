#!/usr/bin/env python3
"""Build a deterministic synthetic initramfs for the isolated QEMU PID1 test."""
from __future__ import annotations

import argparse
import gzip
import stat
import struct
from pathlib import Path


def newc_entry(name: str, mode: int, data: bytes = b"", *, rdev=(0, 0),
               inode: int = 1) -> bytes:
    encoded_name = name.encode("ascii") + b"\0"
    devmajor, devminor = 0, 0
    fields = (
        inode, mode, 0, 0, 2 if stat.S_ISDIR(mode) else 1, 0, len(data),
        devmajor, devminor, rdev[0], rdev[1], len(encoded_name), 0,
    )
    header = b"070701" + b"".join(f"{value:08x}".encode("ascii") for value in fields)
    record = header + encoded_name
    record += b"\0" * ((-len(record)) % 4)
    record += data
    record += b"\0" * ((-len(data)) % 4)
    return record


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--init", required=True, type=Path)
    parser.add_argument("--policy", required=True, type=Path)
    parser.add_argument("--scenario", required=True,
                        choices=("healthy", "overheat", "missing-temp",
                                 "bad-policy", "abort", "startup-delay",
                                 "signal-abort", "poweroff-fail"))
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    init_bytes = args.init.read_bytes()
    policy = args.policy.read_text(encoding="ascii")
    temperature = "42000\n"
    include_temperature = True
    if args.scenario == "overheat":
        temperature = "96000\n"
    elif args.scenario == "missing-temp":
        include_temperature = False
    elif args.scenario == "bad-policy":
        policy = policy.replace("board_limits_validated=1\n",
                                "board_limits_validated=0\n", 1)
        if "board_limits_validated=0\n" not in policy:
            raise SystemExit("QEMU fixture lacks the expected policy field")

    files: list[tuple[str, int, bytes, tuple[int, int]]] = [
        (".", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("dev", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("proc", stat.S_IFDIR | 0o555, b"", (0, 0)),
        ("etc", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("etc/aura", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("tests", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("tests/sys", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("tests/sys/class", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("tests/sys/class/thermal", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("tests/sys/class/thermal/thermal_zone0", stat.S_IFDIR | 0o755, b"", (0, 0)),
        ("init", stat.S_IFREG | 0o755, init_bytes, (0, 0)),
        ("etc/aura/thermal.conf", stat.S_IFREG | 0o600,
         policy.encode("ascii"), (0, 0)),
        ("tests/sys/class/thermal/thermal_zone0/type", stat.S_IFREG | 0o444,
         b"aura_test_cpu\n", (0, 0)),
        ("dev/console", stat.S_IFCHR | 0o600, b"", (5, 1)),
        ("dev/null", stat.S_IFCHR | 0o666, b"", (1, 3)),
    ]
    if include_temperature:
        files.append(("tests/sys/class/thermal/thermal_zone0/temp",
                      stat.S_IFREG | 0o444, temperature.encode("ascii"), (0, 0)))

    archive = bytearray()
    for inode, (name, mode, data, device) in enumerate(files, start=1):
        archive.extend(newc_entry(name, mode, data, rdev=device, inode=inode))
    archive.extend(newc_entry("TRAILER!!!", 0, inode=len(files) + 1))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(gzip.compress(bytes(archive), mtime=0))
    print(f"INITRAMFS_BUILT scenario={args.scenario} entries={len(files) + 1} "
          f"bytes={args.output.stat().st_size} path={args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
