# Phase 28A — Protected boot preparation

**Status: PARTIAL; GO/NO-GO: NO-GO for Phase 28B.** No phone partition was flashed.

## Verified current state

Unlocked CPH2411, stock OOS14 `.640` operational, slot `_b`, orange verified-boot state. ADB is authorized. Standard `fastboot boot` rejected even the exact verified stock boot image with `remote: unknown command`. Stock boot, vendor_boot, DTBO and vbmeta artifacts match the retained OTA manifest. Boot A/B, vendor_boot_b capacities are 64MiB. Phase25 full-system QEMU Debian Bash PID1 test passes but does not emulate MT6895 or the stock kernel.

## v0.4 disposition

No physical-safe v0.4 candidate is approved. v0.3 init reports `AURA_THERMAL_STATUS=UNKNOWN`, but then continues to open a local root shell and retries indefinitely. That is truthful diagnostic behavior for QEMU, not sufficient for unattended physical boot. Native Linux has no demonstrated thermal-zone mapping, valid sensor readings, charger/battery protections, watchdog/automatic shutdown, or independent external cutoff. The stock Android thermal HAL readings cannot be carried into native PID1 as evidence. A shutdown-on-unknown policy also cannot safely shut down without validating the platform poweroff path. Therefore a source-only fail-closed label would not create the required physical safety mechanism.

Android stock generic/vendor ramdisk composition and OnePlus LK fixups are not reproduced; stock SELinux is enforcing and AURA does not load Android policy. A native minimal policy and safe early-init device access are unverified. No speculative policy disable/permissive setting was added. No changes were made to v0.3 or its accepted hashes. A separate candidate needs a board-specific thermal daemon/driver validation and explicit shell/USB activation gating before physical consideration.

## Restoration and persistent boot risk

The retained exact `.640` boot image is verified and its target partition capacity is known. Fastboot remains available and stock Android booted after the unlock and RAM-boot probe. This supports a possible boot_b restore if the bootloader and USB connection remain functional; it is not proof of recovery from a corrupted boot chain, damaged LK, or loss of Fastboot. OTA recovery cannot be assumed to repair those failures. No exact offline hard-brick/service procedure was established. Slot `_a` is not treated as a disposable backup. Given `fastboot boot` is unavailable, the next AURA hardware test would require a persistent boot_b write and separate risk decision.

## Phase 28A decision

| Requirement | Result |
|---|---|
| v0.3 implementation reviewed | PASS |
| Protected physical v0.4 candidate | BLOCKED; thermal, abort, SELinux and vendor init unresolved |
| Exact stock integrity and boot_b capacity | PASS |
| Temporary boot | NOT SUPPORTED by observed LK (`unknown command`) |
| Credible hard-brick restoration | BLOCKED |
| Focused offline QEMU full-system test | PASS for Phase25 generic Debian Bash PID1, not the phone kernel |
| Phase 28B persistent boot readiness | NO-GO |

**Smallest next experiment:** resolve a deterministic native thermal source and safe cutoff on a board-identical MT6895 setup or obtain an independently validated hardware watchdog/cutoff plan; separately establish a verified boot_b restore command/path while Fastboot is functional. Then implement/test fail-closed v0.4 on QEMU using the same stock kernel/initramfs path and fault injection. Do not flash until those gates pass.

Evidence: [`AURA_PHASE22_BOOTLOADER_UNLOCK_RESULTS.md`](AURA_PHASE22_BOOTLOADER_UNLOCK_RESULTS.md), [`AURA_PHASE23_PHYSICAL_LINUX_BOOT.md`](AURA_PHASE23_PHYSICAL_LINUX_BOOT.md), [`AURA_PHASE25_NATIVE_DEBIAN_ROOTFS.md`](AURA_PHASE25_NATIVE_DEBIAN_ROOTFS.md), [`AURA_PHASE15_PHYSICAL_BOOT_ENABLEMENT.md`](AURA_PHASE15_PHYSICAL_BOOT_ENABLEMENT.md), [`../logs/AURA_Phase23_VerifiedStockTempBoot_20261209.txt`](../logs/AURA_Phase23_VerifiedStockTempBoot_20261209.txt), [`../logs/AURA_Phase25_QEMU_PASS_20261209.txt`](../logs/AURA_Phase25_QEMU_PASS_20261209.txt).

## Phase 28A.1 clarification — 10 December 2026

Phase 28A.1 subsequently confirmed the bootloader-reported active `.640` overlay index (`ro.boot.dtbo_idx=0`) and parsed the retained entry-00 thermal map: 42 zones, MT6895 LVTS sensors, and one `soc_max` critical trip at 116.5 °C. The exact stock kernel config contains a 100 ms thermal emergency-poweroff fallback and the stock Android kernel loads `soc_temp_lvts`. This improves the static evidence cited above. It does **not** demonstrate native Linux sensor reads, driver probe, watchdog handoff, trip response, actual poweroff, or stock restore after a persistent boot failure. The Phase 28B/physical-boot NO-GO remains. See [`AURA_PHASE28A1_ENGINEERING_RESULTS.md`](AURA_PHASE28A1_ENGINEERING_RESULTS.md) and [`AURA_PHASE15_DTBO_SELECTION.md`](AURA_PHASE15_DTBO_SELECTION.md).
