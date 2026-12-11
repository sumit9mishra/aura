# AURA Phase 4 — Test Results

## Executed in this phase

- v0.4 Python unit suite: **63/63 passed**, log `../../../logs/AURA_Phase4_V04PythonTests_20261210T061521Z.txt`, SHA-256 `c387d78dce07dc966bd005ecd7dc0bfda22e4217c414969814d15444f0de237b`.
- Published native build manifest: **12/12 hashes passed**, including executable and initramfs artifacts. Phase 4 verification command returned `NATIVE_MANIFEST_ERRORS=0`.
- v0.4 boot candidate structural/hash verifier: **PASS**, log `../../../logs/AURA_Phase4_BootCandidateAudit_20261210T061521Z.txt`, SHA-256 `f9a37cdebd71c36bd02d2182452847e5041ca82483741f8925b9d18463090836`.
- Live device and vendor/init inspection: read-only ADB completed; no phone writes or boot attempt.

## Reused preserved Phase 28A.1.4 evidence

The full Debian execution log `../../../logs/AURA_Phase28A1_ResumeEngineering_20261210T052610Z.txt` (SHA-256 `4731a97e918d2a423d416b846eb065c3e3e411970062d93bd30cfd1ba7f372fd`) records 63/63 master tests, 19/19 subsystem tests, **18/18 host C**, **18/18 AArch64 C under qemu-user**, deterministic initramfs comparisons and **5/5 generic ARM64 QEMU PID 1 cases**. These cases use a generic QEMU `virt` machine and synthetic sensor fixtures.

## Interpretation

All relevant offline software and artifact checks pass. This does not validate OnePlus bootloader image acceptance, actual MT6895 thermal sampling or trips, watchdog state/handoff, SELinux, USB gadget communication, display/touch, charging, recovery or a physical Linux boot. The production thermal policy remains disabled and fail-closed. No acceptance threshold was weakened, and no physical test was run.
