# AURA minimal diagnostic candidate v0.5

This is isolated offline source. It has not been placed in an Android boot image
and must not be installed on the phone.

## Contract

- PID 1 is a static C program. It does not invoke a shell, fork workers, or
  execute external commands.
- The production CPH2411 policy gate is compile-time disabled by default. Even
  a complete-looking policy is rejected until the gate is deliberately enabled
  after exact-device validation. The supplied CPH2411 policy file is
  intentionally invalid, so it requests kernel power-off before starting USB
  or any service.
- Critical temperature, malformed/missing/sentinel readings, unknown zones,
  missing configured zones, mount/configfs errors, USB errors, operator abort,
  signal abort, and deadline expiry all produce stable markers and request a
  single Linux power-off. If the syscall returns, PID 1 emits the physical
  power-key fallback and remains blocked; it never falls through to a shell.
- The diagnostic window is bounded to at most 120 seconds by policy. Only
  `PING`, `STATUS`, and `ABORT` are accepted over CDC ACM. No command execution,
  filesystem service, network forwarding, or root shell is exposed.
- USB gadget setup binds only a unique discovered UDC and refuses to overwrite
  an existing `aura` gadget. The QEMU fixture's VID/PID and thermal thresholds
  are test values and are rejected by a production build.

## Validation

Run `scripts/build_and_test.sh` in a Linux environment with GCC, the AArch64
cross compiler, `qemu-aarch64`, `file`, `readelf`, and `nm`. It runs host unit
tests, builds a static ARM64 test binary, executes that binary under QEMU user
emulation, checks reproducible builds, and audits the production PID 1 ELF for
an interpreter or shell/exec/fork imports. It does not emulate the CPH2411
kernel, initramfs merge order, device tree, display, modem, or actual USB
controller behavior.

The synthetic thresholds and USB identifiers exist only to fault-inject the
logic. They are not CPH2411 safety limits or approved USB IDs. No watchdog is
opened and no watchdog handoff is claimed. A successful QEMU run would validate
the compiled control logic only; physical thermal power-off and gadget binding
remain unproven until separately reviewed on the exact device.

## v0.5.1 repair and full-system QEMU harness

The v0.5.1 source repair keeps `-Werror`, stack protection, FORTIFY, and
`-Wformat-truncation=2`. `tests/test_candidate.c` constructs paths through a
checked helper and tests exact-fit, too-small, and oversized inputs. The
duplicate `qemu_policy` string was removed because the tests already load
`config/thermal.conf.qemu-only`. UDC discovery rejects names longer than its
destination buffer before copying or creating a gadget.

On Ubuntu 24.04 or the existing Google Cloud Shell, run:

```sh
bash scripts/cloudshell_acceptance.sh
```

The runner installs its build dependencies, runs source checks, host C tests,
ARM64 reproducibility and QEMU user-mode tests, then builds a separate QEMU
PID 1 and boots it under `qemu-system-aarch64`. If no kernel is supplied in
`AURA_QEMU_ARM64_KERNEL`, it retrieves a generic ARM64 kernel package from
Debian's signed `trixie` repository, verifies the signed package index and
package hash, and checks the required kernel configuration. That generic
kernel is only for QEMU `virt`; it is not a CPH2411 kernel or phone boot image.

The full-system harness uses a synthetic initramfs and test-only compile
definition. It mounts proc only, reads temperatures from `/tests/sys`, and
reports over the emulated serial console. It never enables production policy,
mounts configfs, or binds a USB controller. Five bounded cases cover healthy
PID 1 startup and deadline shutdown, over-temperature, missing temperature,
invalid safety policy, and explicit abort. Serial transcripts are retained in
`logs/`. Passing this harness does not establish physical-device thermal, USB,
kernel, DTB, or recovery compatibility.
