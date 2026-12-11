# AURA v0.4 Production Implementation Audit

## What is implemented

- Static ARM64 `aura-init` and `aura-guard` plus a deterministic production initramfs. The selected published build has 12 manifest entries, all rehashed successfully.
- The C policy parser validates exact model/build and DT indices/hash; rejects duplicate/unknown fields, unsafe paths, writable policy files and sysfs-root escapes. Guard reads are bounded and fail closed on absent/invalid battery or sensor input, stale counters, critical values or mismatched sensor identity.
- Production thermal policy intentionally sets `board_limits_validated=0` and contains no board sensors. Therefore it cannot yield a healthy result; PID 1 logs a preflight failure and safe-halts before services.
- Physical watchdog opening is compile-time disabled (`AURA_WATCHDOG_PHYSICAL_ENABLED=0`). The default action backend cannot power off/reboot. No root shell, app, broker or arbitrary executable is launched.
- QEMU-only images use synthetic sysfs and explicitly separate test macros/fixtures; they are not production policy.

## Findings and limits

The audit found no reason to weaken the guard or tests. Current policy cannot support a physical boot, by design. If the policy is later enabled with an exact CPH2411 set, PID 1 reaches a Linux watchdog-open call that currently returns `EPERM`; it still has no verified shutdown action. The guard checks freshness counters, but no CPH2411 sensor counter name or mapping has been verified. A monotonic-time deadline around reads does not interrupt a truly stalled kernel read; hardware-level fault tolerance remains outside this userspace guard.

The code does not implement a full mobile OS, graphics, storage, mounts, charging control, modules, USB gadget, SELinux policy loading or app services. `safe_halt()` waits and reaps; it does not power off. Passing host/QEMU tests validates the tested code paths only.

## Acceptance

Current Phase 4 run: v0.4 Python suite **63/63 PASS**; candidate structure/hash audit **PASS**; published build checksums **12/12 PASS**. Prior Phase 28A.1.4: host C **18/18**, AArch64 under qemu-user **18/18**, generic ARM64 QEMU PID 1 **5/5**, reproducible packaging PASS. None are MT6895 hardware tests.

Source reviewed under `phase28a1-delivery/v04-prototype/native/`; evidence logs are listed in [test results](../12_Acceptance_Tests/AURA_PHASE4_TEST_RESULTS.md). The independent candidate verifier is `../../../scripts/AURA_Phase4_VerifyBootCandidate.py`.
