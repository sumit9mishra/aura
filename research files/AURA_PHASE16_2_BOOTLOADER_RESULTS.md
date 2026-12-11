# AURA Phase 16.2 — Read-only Bootloader Results

**Date:** 9 December 2026 (Asia/Kolkata)  
**Status:** PASS for identity/capability capture; unlock blocked.  
**Device action:** one authorized transition from Android to bootloader Fastboot, read-only `getvar`/unlock-ability queries, then `fastboot reboot` to Android. No unlock, erase, flash, slot change, or image boot.

## Observed Fastboot state

| Query | Result |
|---|---|
| `product` | `k6895v1_64` |
| `is-userspace` | `no` (bootloader Fastboot, not fastbootd) |
| `version-bootloader` | `k6895v1_64_c0edacf_202409300352` |
| Fastboot protocol version | `0.5` |
| `current-slot` | `b` |
| `unlocked` | `no` |
| `secure` | `yes` |
| `fastboot flashing get_unlock_ability` | `unlock_ability is false` |
| `has-slot:boot` / `slot-count` | `yes` / `2` |
| `max-download-size` | `0x4000000` (64 MiB transfer limit; not a partition-capacity response) |
| `partition-size:boot` / `partition-type:boot` | Blank for the unsuffixed alias in this query |

## Historical comparison and interpretation

The retained exact-device Fastboot capture [`../Recovery/fastboot-vars.txt`](../Recovery/fastboot-vars.txt) reports both `boot_a` and `boot_b` as raw `0x4000000` partitions, `vendor_boot_a/b` as `0x4000000`, `dtbo_a/b` as `0x800000`, and `vbmeta_a/b` as `0x800000`. It also records `has-slot:boot=yes`, `slot-count=2`, product `k6895v1_64`, secure and locked. That capture predates this run and showed slot `a`; the current live run showed slot `b`. The current unsuffixed partition-size query was blank, so the historical partition size is not represented as a fresh measurement. `max-download-size` must not be substituted for partition size.

The decisive live result is `unlock_ability=false`. The Android-side OEM-unlock settings previously read as unavailable/false. Therefore the supported unlock precondition is **not currently satisfied**. No physical confirmation prompt was bypassed; no toggle or account state was changed. This evidence does not determine whether the setting can become eligible later or prove any exact-device unlock workflow.

## Current Android state after return

The authorized non-writing `fastboot reboot` returned to ADB. The follow-up read-only properties were: model `CPH2411`, build `CPH2411_14.0.0.640(EX01)`, active slot `_b`, `ro.boot.flash.locked=1`, and `ro.boot.verifiedbootstate=green`. The device is bootable into stock Android at the end of this Phase 16.2 session. No partition was modified.

## Evidence and limits

- Raw, serial-redacted capture: [`../logs/AURA_Phase16_2_BootloaderReadOnly_20261209.txt`](../logs/AURA_Phase16_2_BootloaderReadOnly_20261209.txt).
- Prior live Android baseline: [`AURA_PHASE16_LIVE_DEVICE_PREFLIGHT.md`](AURA_PHASE16_LIVE_DEVICE_PREFLIGHT.md).
- Historical partition map: [`../Recovery/fastboot-vars.txt`](../Recovery/fastboot-vars.txt).
- Fastboot did not return a current partition size/type for unsuffixed `boot`; no suffixed `boot_a/b` capacity query was made during this session. `fastboot boot` capability was not tested because a command attempt would boot an image.
- This capture does not establish warranty effect, wait/token/account requirements, physical unlock acceptance, restore after hard brick, or OEM acceptance of altered boot content.

## Decision

**NO-GO for unlock and experimental boot.** First, resolve how/if the OEM unlock state can legitimately become eligible for this exact CPH2411 software and obtain exact-model recovery/service guidance. Independently close candidate AVB acceptance, Linux thermal watchdog/abort, SELinux/PID 1 handoff and a tested return-to-stock procedure. The read-only Fastboot result is a blocker finding, not authorization or instruction to change settings.
