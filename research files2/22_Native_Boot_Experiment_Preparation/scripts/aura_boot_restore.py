#!/usr/bin/env python3
"""Fail-closed, dry-run-first stock boot_b restoration rehearsal.

This host tool supports only the preserved CPH2411 OOS14 .640 stock boot image
and the exact previously booted Magisk image. It never unlocks, changes slots,
flashes any partition other than boot_b, or attempts automatic recovery writes.
The mutating mode is deliberately interactive and is NOT used by this project
preparation session.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import secrets
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Protocol


ROOT = Path(__file__).resolve().parents[3]
ADB = ROOT / "tools" / "android-platform-tools-latest" / "platform-tools" / "adb.exe"
FASTBOOT = ROOT / "tools" / "android-platform-tools-latest" / "platform-tools" / "fastboot.exe"
TICKET_TTL_SECONDS = 20 * 60
COMMAND_TIMEOUT_SECONDS = 8
ANDROID_BOOT_TIMEOUT_SECONDS = 150


@dataclass(frozen=True)
class ImageSpec:
    kind: str
    path: Path
    sha256: str
    size: int
    confirmation: str


IMAGES = {
    "stock": ImageSpec(
        "stock",
        ROOT / "Recovery" / "OOS14_Phase2_20261208" / "ota_reconstructed" / "boot.img",
        "69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea",
        67_108_864,
        "RESTORE STOCK BOOT_B",
    ),
    "rooted": ImageSpec(
        "rooted",
        ROOT / "research files2" / "18_Phase4C_Root_and_Physical_Debian"
        / "artifacts" / "magisk_stock_patch_20261211T1136IST"
        / "magisk_patched-31100_Vynw0.img",
        "e9e900b4c57a52d44fb6b9fb157d3eeb8e7da10eda58eaee6a9f504f0342214f",
        67_108_864,
        "REINSTALL VERIFIED ROOTED BOOT_B",
    ),
}


class GateError(RuntimeError):
    """A precondition failed; no write should follow."""


@dataclass(frozen=True)
class CommandResult:
    code: int
    stdout: str = ""
    stderr: str = ""

    @property
    def combined(self) -> str:
        return f"{self.stdout}\n{self.stderr}"


@dataclass(frozen=True)
class FastbootSnapshot:
    serial: str
    product: str
    current_slot: str
    unlocked: str
    is_userspace: str
    boot_b_size: int


class RestoreBackend(Protocol):
    def flash(self, serial: str, target: str, image: Path) -> CommandResult: ...
    def reboot(self, serial: str) -> CommandResult: ...
    def wait_android(self, serial: str, kind: str, timeout: int) -> dict[str, str] | None: ...


class RealBackend:
    def __init__(self, adb: Path = ADB, fastboot: Path = FASTBOOT):
        self.adb = adb
        self.fastboot = fastboot
        self.history: list[str] = []

    @staticmethod
    def _safe_command_label(args: list[str]) -> str:
        visible: list[str] = []
        skip_serial = False
        for value in args:
            if skip_serial:
                skip_serial = False
                continue
            if value == "-s":
                skip_serial = True
                continue
            visible.append(value)
        return " ".join(visible)

    def _run(self, args: list[str], timeout: int = COMMAND_TIMEOUT_SECONDS) -> CommandResult:
        label = RealBackend._safe_command_label(args)
        try:
            p = subprocess.run(args, capture_output=True, text=True, timeout=timeout, check=False)
        except subprocess.TimeoutExpired as exc:
            self.history.append(f"COMMAND={label}\nRESULT=TIMEOUT timeout_seconds={timeout}")
            raise GateError(f"command timed out after {timeout}s: {Path(args[0]).name}") from exc
        except OSError as exc:
            self.history.append(f"COMMAND={label}\nRESULT=HOST_TOOL_ERROR error={type(exc).__name__}")
            raise GateError(f"host tool could not run: {Path(args[0]).name}") from exc
        if args and args[-1] == "devices":
            stdout = "<device serials omitted>"
            stderr = p.stderr or ""
        else:
            stdout = p.stdout or ""
            stderr = p.stderr or ""
        self.history.append(
            f"COMMAND={label}\nEXIT={p.returncode}\nSTDOUT={stdout.rstrip()}\nSTDERR={stderr.rstrip()}"
        )
        return CommandResult(p.returncode, p.stdout or "", p.stderr or "")

    def adb_devices(self) -> list[tuple[str, str]]:
        r = self._run([str(self.adb), "devices"])
        if r.code != 0:
            raise GateError("ADB device listing failed")
        return parse_devices(r.stdout, "device")

    def fastboot_devices(self) -> list[tuple[str, str]]:
        r = self._run([str(self.fastboot), "devices"])
        if r.code != 0:
            raise GateError("Fastboot device listing failed")
        return parse_devices(r.stdout, "fastboot")

    def adb_get(self, serial: str, prop: str) -> str:
        r = self._run([str(self.adb), "-s", serial, "shell", "getprop", prop])
        if r.code != 0:
            raise GateError(f"ADB read failed for {prop}")
        return r.stdout.strip()

    def fastboot_getvar(self, serial: str, name: str) -> str:
        r = self._run([str(self.fastboot), "-s", serial, "getvar", name])
        if r.code != 0:
            raise GateError(f"Fastboot could not read required variable: {name}")
        match = re.search(rf"(?:\(bootloader\)\s*)?{re.escape(name)}:\s*([^\r\n]+)", r.combined, re.I)
        if not match:
            raise GateError(f"Fastboot omitted required variable: {name}")
        return match.group(1).strip()

    def snapshot_fastboot(self, serial: str) -> FastbootSnapshot:
        product = self.fastboot_getvar(serial, "product")
        slot = self.fastboot_getvar(serial, "current-slot")
        unlocked = self.fastboot_getvar(serial, "unlocked")
        userspace = self.fastboot_getvar(serial, "is-userspace")
        size_text = self.fastboot_getvar(serial, "partition-size:boot_b")
        try:
            # Fastboot partition-size getvars are hexadecimal. AOSP fastboot
            # explicitly normalizes bootloaders that omit the 0x prefix.
            normalized_size = size_text.strip()
            if not normalized_size.lower().startswith("0x"):
                normalized_size = "0x" + normalized_size
            size = int(normalized_size, 0)
        except ValueError as exc:
            raise GateError("Fastboot boot_b size is not a parseable integer") from exc
        return FastbootSnapshot(serial, product, slot, unlocked, userspace, size)

    def flash(self, serial: str, target: str, image: Path) -> CommandResult:
        return self._run([str(self.fastboot), "-s", serial, "flash", target, str(image)], timeout=90)

    def reboot(self, serial: str) -> CommandResult:
        return self._run([str(self.fastboot), "-s", serial, "reboot"], timeout=20)

    def wait_android(self, serial: str, kind: str, timeout: int) -> dict[str, str] | None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            try:
                devices = self.adb_devices()
            except GateError as exc:
                # A successful Fastboot reboot briefly removes the device from
                # ADB while Android starts. Wait only for an empty list; an
                # unauthorized/wrong-state or multiple-device result remains
                # a hard failure.
                if str(exc) != "no device device connected":
                    raise
                time.sleep(2)
                continue
            if len(devices) > 1:
                raise GateError("multiple ADB devices appeared after reboot")
            if len(devices) == 1 and devices[0] == (serial, "device"):
                props = {
                    "model": self.adb_get(serial, "ro.product.model"),
                    "product": self.adb_get(serial, "ro.product.device"),
                    "build": self.adb_get(serial, "ro.build.display.id"),
                    "slot": self.adb_get(serial, "ro.boot.slot_suffix"),
                    "boot_completed": self.adb_get(serial, "sys.boot_completed"),
                }
                # ADB can reconnect before Android finished init. Wait for the
                # explicit boot-complete property before declaring a failure.
                if props["boot_completed"] != "1":
                    time.sleep(2)
                    continue
                props["selinux"] = self._adb_shell_one(serial, "getenforce")
                if kind == "rooted":
                    props["su_id"] = self._adb_shell_one(serial, "su -c id")
                return props
            time.sleep(2)
        return None

    def _adb_shell_one(self, serial: str, command: str) -> str:
        r = self._run([str(self.adb), "-s", serial, "shell", command])
        if r.code != 0:
            raise GateError("post-boot ADB verification command failed")
        return r.stdout.strip()


def parse_devices(output: str, required_state: str) -> list[tuple[str, str]]:
    devices: list[tuple[str, str]] = []
    for line in output.splitlines():
        line = line.strip()
        if not line or line.lower().startswith("list of devices"):
            continue
        fields = line.split()
        if len(fields) >= 2:
            devices.append((fields[0], fields[1]))
        elif fields:
            devices.append((fields[0], "unknown"))
    if not devices:
        raise GateError(f"no {required_state} device connected")
    if len(devices) != 1:
        raise GateError(f"expected exactly one connected device; found {len(devices)}")
    if devices[0][1] != required_state:
        raise GateError(f"device state is {devices[0][1]}, expected {required_state}")
    return devices


def verify_image(spec: ImageSpec, path: Path | None = None) -> str:
    candidate = path or spec.path
    if not candidate.is_file():
        raise GateError(f"required {spec.kind} image is missing")
    if candidate.stat().st_size != spec.size:
        raise GateError(f"{spec.kind} image size mismatch")
    digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
    if digest != spec.sha256:
        raise GateError(f"{spec.kind} image SHA-256 mismatch")
    return digest


def validate_android_preflight(props: dict[str, str]) -> None:
    expected = {
        "model": "CPH2411",
        "product": "OP5566L1",
        "build": "CPH2411_14.0.0.640(EX01)",
        "slot": "_b",
        "boot_completed": "1",
    }
    for key, value in expected.items():
        if props.get(key) != value:
            raise GateError(f"Android preflight mismatch: {key}")


def fingerprint(salt_hex: str, serial: str) -> str:
    return hashlib.sha256(bytes.fromhex(salt_hex) + serial.encode("utf-8")).hexdigest()


def make_ticket(props: dict[str, str], serial: str, kind: str, digest: str,
                now: float | None = None) -> dict[str, object]:
    validate_android_preflight(props)
    salt = secrets.token_hex(16)
    now = time.time() if now is None else now
    return {
        "format": 1,
        "created_epoch": int(now),
        "expires_epoch": int(now) + TICKET_TTL_SECONDS,
        "serial_salt": salt,
        "serial_fingerprint": fingerprint(salt, serial),
        "model": props["model"],
        "product": props["product"],
        "build": props["build"],
        "slot": props["slot"],
        "target": "boot_b",
        "image_kind": kind,
        "image_sha256": digest,
    }


def validate_ticket(ticket: dict[str, object], now: float | None = None) -> None:
    now = time.time() if now is None else now
    if ticket.get("format") != 1:
        raise GateError("unsupported or malformed preflight ticket")
    created, expires = ticket.get("created_epoch"), ticket.get("expires_epoch")
    if not isinstance(created, int) or not isinstance(expires, int) or now < created or now > expires:
        raise GateError("preflight ticket is expired or has an invalid clock range")
    if expires - created != TICKET_TTL_SECONDS:
        raise GateError("preflight ticket lifetime is invalid")
    if ticket.get("target") != "boot_b" or ticket.get("slot") != "_b":
        raise GateError("ticket does not bind to the confirmed active boot_b slot")
    if ticket.get("image_kind") not in IMAGES:
        raise GateError("ticket image kind is not supported")
    spec = IMAGES[str(ticket["image_kind"])]
    if ticket.get("image_sha256") != spec.sha256:
        raise GateError("ticket image hash is not the pinned artifact")


def validate_fastboot(snapshot: FastbootSnapshot, ticket: dict[str, object]) -> None:
    validate_ticket(ticket)
    salt = str(ticket.get("serial_salt", ""))
    if not re.fullmatch(r"[0-9a-f]{32}", salt):
        raise GateError("ticket serial-binding salt is malformed")
    if fingerprint(salt, snapshot.serial) != ticket.get("serial_fingerprint"):
        raise GateError("Fastboot device differs from the ADB-preflight phone")
    checks = {
        "product": (snapshot.product, "k6895v1_64"),
        "current-slot": (snapshot.current_slot, "b"),
        "unlocked": (snapshot.unlocked.lower(), "yes"),
        "is-userspace": (snapshot.is_userspace.lower(), "no"),
        "boot_b partition size": (snapshot.boot_b_size, IMAGES[str(ticket["image_kind"])].size),
    }
    for name, (actual, expected) in checks.items():
        if actual != expected:
            raise GateError(f"Fastboot preflight mismatch: {name}")


def validate_android_result(props: dict[str, str], kind: str) -> None:
    validate_android_preflight(props)
    if props.get("selinux") != "Enforcing":
        raise GateError("Android returned with unexpected SELinux state")
    if kind == "rooted":
        su_id = props.get("su_id", "")
        if "uid=0(root)" not in su_id or "context=u:r:magisk:s0" not in su_id:
            raise GateError("rooted image did not return verified Magisk root")


@dataclass(frozen=True)
class RestoreOutcome:
    status: str
    detail: str
    flashed: bool = False
    rebooted: bool = False


def fastboot_boot_b_write_succeeded(result: CommandResult) -> bool:
    """Require explicit successful transfer and write lines, not just exit 0."""
    if result.code != 0:
        return False
    lines = result.combined.splitlines()
    sent = any(re.search(r"^\s*Sending\s+'boot_b'.*\bOKAY\b", line, re.I) for line in lines)
    written = any(re.search(r"^\s*Writing\s+'boot_b'\s+OKAY\b", line, re.I) for line in lines)
    return sent and written


def run_restore(kind: str, ticket: dict[str, object], snapshot: FastbootSnapshot,
                image: Path, backend: RestoreBackend, *, execute: bool,
                confirmation: str = "", android_timeout: int = ANDROID_BOOT_TIMEOUT_SECONDS) -> RestoreOutcome:
    spec = IMAGES[kind]
    validate_fastboot(snapshot, ticket)
    digest = verify_image(spec, image)
    if digest != ticket.get("image_sha256"):
        raise GateError("image changed after Android preflight")
    if image.stat().st_size != snapshot.boot_b_size:
        raise GateError("image size does not exactly match confirmed boot_b target")
    if not execute:
        return RestoreOutcome("DRY_RUN", f"would flash only boot_b from pinned {kind} image, reboot, and verify Android")
    if confirmation != spec.confirmation:
        raise GateError("explicit image-specific confirmation phrase did not match")

    try:
        flashed = backend.flash(snapshot.serial, "boot_b", image)
    except GateError as exc:
        return RestoreOutcome("FLASH_OUTCOME_UNKNOWN_STOP", f"Fastboot flash timed out or disconnected ({exc}); do not reboot or issue another write until state is rechecked")
    if flashed.code != 0:
        return RestoreOutcome("FLASH_FAILED_STOP", "flash failed; no reboot or second write was attempted")
    if not fastboot_boot_b_write_succeeded(flashed):
        return RestoreOutcome("FLASH_OUTCOME_UNKNOWN_STOP", "Fastboot exited zero but explicit Sending/Writing boot_b OKAY lines were absent; no reboot or second write was attempted")
    rebooted = backend.reboot(snapshot.serial)
    if rebooted.code != 0:
        return RestoreOutcome("FLASHED_REBOOT_UNCONFIRMED", "boot_b write returned success but reboot command failed; no further write attempted", True, False)
    actual = backend.wait_android(snapshot.serial, kind, android_timeout)
    if actual is None:
        return RestoreOutcome("ANDROID_STARTUP_UNVERIFIED", "boot_b was written; Android did not reach the bounded verification point; no automatic recovery write attempted", True, True)
    try:
        validate_android_result(actual, kind)
    except GateError as exc:
        return RestoreOutcome("ANDROID_VERIFY_FAILED_STOP", f"{exc}; no automatic second write attempted", True, True)
    return RestoreOutcome("RESTORE_VERIFIED", f"Android .640 slot _b verified after {kind} boot restore", True, True)


def collect_android_preflight(backend: RealBackend, kind: str) -> tuple[str, dict[str, str]]:
    devices = backend.adb_devices()
    serial, _ = devices[0]
    props = {
        "model": backend.adb_get(serial, "ro.product.model"),
        "product": backend.adb_get(serial, "ro.product.device"),
        "build": backend.adb_get(serial, "ro.build.display.id"),
        "slot": backend.adb_get(serial, "ro.boot.slot_suffix"),
        "boot_completed": backend.adb_get(serial, "sys.boot_completed"),
    }
    validate_android_preflight(props)
    verify_image(IMAGES[kind])
    return serial, props


def collect_fastboot_snapshot(backend: RealBackend, ticket: dict[str, object]) -> FastbootSnapshot:
    devices = backend.fastboot_devices()
    serial, _ = devices[0]
    salt = str(ticket.get("serial_salt", ""))
    if fingerprint(salt, serial) != ticket.get("serial_fingerprint"):
        raise GateError("connected Fastboot phone does not match the fresh ADB ticket")
    snapshot = backend.snapshot_fastboot(serial)
    validate_fastboot(snapshot, ticket)
    return snapshot


def write_ticket(path: Path, ticket: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            json.dump(ticket, stream, indent=2, sort_keys=True)
            stream.write("\n")
    except FileExistsError as exc:
        raise GateError("refusing to overwrite an existing one-time preflight ticket") from exc


def persist_session_log(backend: RealBackend, summary: str, ticket_path: Path | None = None) -> Path:
    log_dir = ROOT / "research files2" / "22_Native_Boot_Experiment_Preparation" / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().astimezone().strftime("%Y%m%dT%H%M%S%z")
    target = log_dir / f"restore-rehearsal-{stamp}.log"
    suffix = 1
    while target.exists():
        target = log_dir / f"restore-rehearsal-{stamp}-{suffix:02d}.log"
        suffix += 1
    lines = [
        "AURA boot_b restoration rehearsal; serial identifiers redacted.",
        f"Timestamp local: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        "No credential, ticket serial fingerprint, or raw device serial is written.",
        f"TICKET_FILE={ticket_path if ticket_path else 'not-applicable'}",
        *backend.history,
        f"SESSION_RESULT={summary}",
    ]
    target.write_text("\n\n".join(lines) + "\n", encoding="utf-8")
    return target


def load_ticket(path: Path) -> dict[str, object]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GateError("cannot read preflight ticket") from exc
    if not isinstance(value, dict):
        raise GateError("preflight ticket must be a JSON object")
    validate_ticket(value)
    return value


def cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true", help="read-only ADB preflight and create short-lived host ticket")
    mode.add_argument("--fastboot", action="store_true", help="read-only Fastboot validation; dry-run unless --execute")
    parser.add_argument("--kind", choices=tuple(IMAGES), default="stock")
    parser.add_argument("--ticket", type=Path, required=True)
    parser.add_argument("--execute", action="store_true", help="flash only after all gates and interactive confirmation")
    args = parser.parse_args(argv)
    if args.prepare and args.execute:
        parser.error("--execute is only valid with --fastboot")
    backend = RealBackend()
    summary = "INCOMPLETE"
    try:
        if args.prepare:
            serial, props = collect_android_preflight(backend, args.kind)
            ticket = make_ticket(props, serial, args.kind, IMAGES[args.kind].sha256)
            write_ticket(args.ticket, ticket)
            print(f"ADB_PREFLIGHT=PASS model={props['model']} product={props['product']} build={props['build']} slot={props['slot']}")
            print(f"IMAGE={args.kind} bytes={IMAGES[args.kind].size} sha256={IMAGES[args.kind].sha256}")
            print(f"TICKET={args.ticket} expires_in_seconds={TICKET_TTL_SECONDS}; device serial is not stored in plaintext")
            print("DEVICE_ACTION=none")
            summary = "ADB_PREFLIGHT_PASS_DEVICE_UNCHANGED"
            return 0

        ticket = load_ticket(args.ticket)
        if str(ticket["image_kind"]) != args.kind:
            raise GateError("--kind does not match ticket")
        snapshot = collect_fastboot_snapshot(backend, ticket)
        spec = IMAGES[args.kind]
        if not args.execute:
            outcome = run_restore(args.kind, ticket, snapshot, spec.path, backend, execute=False)
            print(f"{outcome.status}: {outcome.detail}")
            print(f"DRY_RUN target=boot_b image={spec.path} sha256={spec.sha256} bytes={spec.size}")
            print("DEVICE_ACTION=none")
            summary = "DRY_RUN_PASS_DEVICE_UNCHANGED"
            return 0

        if not sys.stdin.isatty():
            raise GateError("mutating mode requires an interactive console")
        print(f"This will overwrite only boot_b on the verified CPH2411 with the pinned {args.kind} image.")
        print("It will then reboot Android and verify OOS14 .640, slot _b, boot completion and SELinux Enforcing.")
        answer = input(f"Type exactly: {spec.confirmation}\n> ").strip()
        if answer != spec.confirmation:
            raise GateError("explicit image-specific confirmation phrase did not match")
        # A ticket is deliberately one-use even when the requested flash fails.
        # A failed attempt requires fresh ADB/Fastboot checks before another one.
        try:
            args.ticket.unlink()
        except OSError as exc:
            raise GateError("could not consume one-time preflight ticket; no flash attempted") from exc
        outcome = run_restore(args.kind, ticket, snapshot, spec.path, backend,
                              execute=True, confirmation=answer)
        print(f"{outcome.status}: {outcome.detail}")
        if outcome.status != "RESTORE_VERIFIED":
            print("STOP: no automatic second write or slot change was attempted.")
            summary = outcome.status
            return 2
        summary = outcome.status
        return 0
    except GateError as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        summary = f"BLOCKED:{exc}"
        return 2
    finally:
        if backend.history:
            try:
                log_path = persist_session_log(backend, summary, args.ticket)
                print(f"EVIDENCE_LOG={log_path}")
            except OSError as exc:
                print(f"EVIDENCE_LOG_FAILED={type(exc).__name__}", file=sys.stderr)


if __name__ == "__main__":
    raise SystemExit(cli())
