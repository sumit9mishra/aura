# AURA Phase 4 — Master Execution Report

**Date:** 10 December 2026 (IST)  
**Disposition:** Hardware evidence improved; first native-Linux boot remains **NO-GO**.  
**Scope boundary:** Read-only ADB, source/artifact inspection, host tests and offline candidate analysis. No reboot, Fastboot/recovery transition, phone setting change, root operation, watchdog open, module insertion, sysfs write or partition operation occurred.

## Work completed

- Revalidated CPH2411 / OP5566L1 / board `k6895v1_64`, project ID 21862, MT6895, OOS14 `.640` / Android 14, kernel `5.10.198-android12-9-o-gde711a41f199`, active slot `_b`, unlocked bootloader, Verified Boot `orange`, dm-verity enforcing and SELinux Enforcing. No serial or IMEI was queried.
- Confirmed bootloader-reported DTB index 0 and DTBO index 0. The exact retained DTBO entry 0 is project-compatible with 21862. Runtime final-FDT fixups and active panel/touch variant remain unresolved.
- Counted 51 Android thermal zones and 11 cooling devices. Battery was 100%, Full, 24.0 °C; USB online. Thermal HAL current values were about CPU/GPU 33.3 °C, NPU 33.4 °C, battery 24.0 °C and skin 28.2 °C. Cached CPU/GPU/NPU values were 62.664 °C and disagreed with current HAL samples. Raw zone `type`/`temp`, Type-C and pstore reads were denied to Android shell.
- Read the live vendor init RCs and hashed 18 thermal-related vendor/ODM policy files. Android init imports property/service-dependent vendor files, performs `mount_all` and runs `tune2fs` on userdata. Several thermal `.conf` files are obfuscated; their thresholds cannot safely be interpreted. The readable ODM XML is not enough to establish native Linux sensor limits.
- Confirmed `mtk_wdt` is loaded and linked to `1c007000.watchdog`; `/dev/watchdog0` is root-only. Watchdog class attributes for state/timeout are absent and the device was not opened. No independent AURA abort or tested poweroff path exists.
- Re-ran the v0.4 Python suite: **63/63 passed**. Independently checked all 12 published build-manifest entries and the v0.4 candidate. The candidate is boot header v4, 4 KiB aligned, 21,278,720 bytes, contains the exact stock kernel SHA-256 and the matching standalone ramdisk, and has `signature_size=0`. It is below the historical 64 MiB boot-size reference; physical bootloader acceptance is not proven.

## Why Phase 4 cannot authorize a boot

The production thermal policy intentionally disables validated limits and fails closed. Native sensor freshness and thermal actions are not verified; the guard would also refuse the observed Full/USB-online state. The candidate's initramfs/vendor-ramdisk handoff and SELinux startup have not been observed on this bootloader. Exact stock OTA files are retained, but stock restoration after a bad custom boot has not been rehearsed; no hard-brick/service recovery kit is established. The historical CPH2411 Fastboot response `remote: unknown command` for `fastboot boot` leaves no demonstrated non-persistent boot route.

## Next engineering milestone

Resolve the native thermal sensor map and policy from exact `.640` artifacts, prove the watchdog/thermal failure response without activating a physical watchdog, and specify a diagnostic channel compatible with safe battery/USB conditions. Reconcile Android/vendor ramdisk and SELinux behavior offline. Reassess recovery feasibility before any later physical-action gate. Do not use a peer-device kernel, DT, panel or firmware as a substitute for CPH2411 project 21862 evidence.

## Evidence

- Live ADB: `../../../logs/AURA_Phase4_LiveReadOnly_20261210T060445Z.txt` — SHA-256 `fb340bb9c2190709e2593249ea02ed3180e01593f4ed7233caf9aeda126d6c3c`.
- Interface supplement: `../../../logs/AURA_Phase4_DeviceInterfaceSupplement_20261210T061430Z.txt` — SHA-256 `7b9c31c48b850b681a382f21dac887139907473c4cd28fd45670a331881ede48`.
- Vendor init and thermal content logs are indexed in the workstream reports; no private device identifier is included.
- Candidate verifier: `../../../scripts/AURA_Phase4_VerifyBootCandidate.py`; candidate SHA-256 `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`.
- Phase 4 report/code/raw-evidence integrity manifest: `PHASE4_SHA256SUMS.txt` in this directory.

See the [acceptance matrix](../12_Acceptance_Tests/AURA_PHASE4_COMPLETE_ACCEPTANCE_MATRIX.md), [unresolved blockers](AURA_PHASE4_UNRESOLVED_BLOCKERS.md) and [final decision](../14_Final_Consolidated_Report/AURA_PHASE4_FINAL_GO_NO_GO.md).
