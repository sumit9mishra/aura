# AURA Consolidated Test Report — Current Checkpoint

**Updated:** 10 December 2026

## Passed evidence

| Suite / artifact | Result | Scope |
|---|---|---|
| Phase 28A.1 thermal-preflight and FDT audit | 20/20 host tests passed; log `../logs/AURA_Phase28A1_AcceptanceTests_Final_20261210.txt`; SHA-256 `dbec1d7dcadcf4d3e03c9c0c7c902f9064495889132c149032ceb9619f88d5ce` | Python logic and static retained DTB artifacts; not hardware runtime. |
| Phase 28A.1 selected thermal DTB/config audit | Completed; log `../logs/AURA_Phase28A1_DTB_ThermalAudit_Final_20261210.txt`; SHA-256 `a158f096faa75abd992b4ff76df6d334ded1e0ecdeb43e97948c59ec6032caaf` | Static `merged-00/04/08` and stock config parsing. |
| v0.4 reference thermal/power guard | **33/33 passed**; log `../logs/AURA_Phase28A1_v04Guard_Tests_20261210.txt`; SHA-256 `edb0a2390b79af7c50216a84940881c4a60143969aa2b7bcbab51b542f331a23` | Synthetic sysfs tests for fail-closed policy and monitor decisions. |
| Phase 28A.1 combined guard, vendor_boot parser and module ABI suite | **40/40 passed** in 1.222 s; `AURA_Phase28A1_Watchdog_Module_Validation_20261210.txt`; SHA-256 `20AC1ED98B3FC14B7F81447FB5CAC8612287A4080053FEC384C47A7ACCAE3589` | Adds read-only exact `.640` vendor_boot CPIO/module metadata and `mtk_wdt.ko` CRC/ABI checks; not target runtime or watchdog safety validation. |
| Complete current Phase 28A.1 + v0.4 host test files | **61/61 passed** (21/21 static/preflight + 40/40 guard/parser/ABI); combined log `AURA_Phase28A1_AllTests_20261210.txt`; SHA-256 `15E1DE6B8D3CFF287216AE122B5CEE8BECCCE27AE6F4D0F04372C0F75BAD1DCF` | Includes new retained-DTB watchdog/reboot-mode property regression. Host-side/static evidence only. |
| Final suite after exact vendor_dlkm and provider-chain audit | **66/66 passed** (21 Phase 28A.1 + 45 v0.4 parser/ABI/guard); `AURA_Phase28A1_AllTests_Final_20261210.txt`; SHA-256 `BCFEDC8D18829A515975A6E4F47393F1989CC969C310552B367C1498F580A00B` | Historical checkpoint, static/host validation only. |
| Phase 28A.1.1 current master mission | **84/84 passed** (21 Phase 28A.1 + 63 v0.4); `../logs/AURA_Phase28A1_MasterMission_TestSuite_20261210.txt`; SHA-256 `18AF948E6E349940FD50244A5A84D0D5DE76341D7E203942A0F4DCF9027C350D` | Adds 18 bounded-supervisor state-machine tests; injected host doubles only, no service launch or platform action. |
| Phase 28A.1.1 EROFS/sparse inventory extension | **98/98 passed** (35 Phase 28A.1 + 63 v0.4); `../logs/AURA_Phase28A1_MasterMission_TestSuite_98_20261210_2.txt`; SHA-256 `C4B4BFFF57A55B96D0B999B3FF7339453A8B229CDC351EDDB5F933F9FBED9051` | Adds 12 synthetic Android sparse-reader tests and 2 EROFS-format/manifest inventory tests; actual vendor/ODM EROFS content was intentionally not parsed. |
| Earlier Phase 12/13/15/19/25/QEMU work | Prior reports record successful generic ARM64/QEMU and reproducibility checks | Historical evidence only; not rerun in this checkpoint and not CPH2411 hardware validation. |

## Failures and corrected handling

- Original v0.3 PID 1 can report thermal `UNKNOWN` and still launch an interactive root shell with unbounded retries. Preserved as historical artifact; v0.4 prototype does not reuse that behavior.
- Android shell could list thermal zones but was denied raw zone reads and module dependency files. No root escalation or settings change was attempted.
- WSL launch had previously failed with `Wsl/E_ACCESSDENIED`; no security bypass was attempted. Native AArch64 build and QEMU validation are consequently not performed here.
- Generic Fastboot RAM boot previously returned `remote: unknown command`; no repeated experiment was performed.

## Not tested in this checkpoint

Physical boot, ARM64 PID 1, actual initramfs/QEMU execution, real thermal sample freshness, kernel throttling/cutoff, poweroff/reboot, watchdog takeover/timeout/close semantics, native USB, SELinux/vendor init, display/touch, wireless, sensors, cameras, radio, restore after a bad boot, production resource limits, or real broker interactions. Stock watchdog and thermal modules are statically ABI-matched and observed loaded under Android; none was inserted or exercised under AURA.

See [v0.4 implementation report](AURA_V04_IMPLEMENTATION_REPORT.md), [Phase 28A.1 evidence](AURA_PHASE28A1_ENGINEERING_RESULTS.md), and [physical readiness](AURA_PHYSICAL_BOOT_READINESS.md).

## Native compiled-code acceptance — 10 December 2026

Latest C run passed **18/18 host tests** and **18/18 static AArch64 tests under qemu-aarch64**. Full-system ARM64 `virt` QEMU passed 5/5: disabled production policy safe-halt/no shell, synthetic healthy PID 1, required-child exit latch/no restart, synthetic thermal trip latch, and missing-sensor fail-closed. Production and QEMU initramfs gzip artifacts were rebuilt twice and byte-compared. The preserved Python suite passed **98/98**. Logs: `../logs/AURA_Phase28A1_v04Native_BuildTest_20261210T023530Z.txt`, `../logs/AURA_Phase28A1_QemuPID1_20261210T023530Z/`, and `../logs/AURA_Phase28A1_MasterMission_TestSuite_98_Final_20261210.txt`.

QEMU used a generic Debian ARM64 kernel and `virt` machine. No MT6895 driver, OnePlus stock kernel, physical thermal sensor, watchdog, USB, SELinux, or poweroff path was validated. The boot candidate contains no Debian rootfs/systemd and intentionally safe-halts with the current disabled production policy. Physical boot is not approved.
