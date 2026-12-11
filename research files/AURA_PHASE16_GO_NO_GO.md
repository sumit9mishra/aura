# AURA Phase 16.1 — Go / No-Go

**Decision: NO-GO for unlock, temporary boot, flash, or any other boot-chain change.**  
**Decision: GO for the read-only ADB preflight and offline artifact validation already completed.**

## Gates

| Gate | Result | Reason |
|---|---|---|
| Live baseline identity | PASS | CPH2411 / OP5566L1 / MT6895; OOS14 `.640`, Android 14, slot `_b`, locked/green confirmed read-only |
| Battery/thermal observation | PARTIAL | 99%, charging, Android HAL telemetry and thresholds visible; direct Linux thermal sysfs denied and cached HAL CPU/GPU reading disagrees with live HAL reading |
| USB diagnostic feasibility | PARTIAL | MTU3/XSPHY/TCPC modules, UDC and role-switch entries visible in Android; gadget ConfigFS absent; no native Linux bind/enumeration tested |
| Recovery artifacts | PASS integrity / BLOCKED recovery | OTA and six boot-chain artifacts rehash to exact saved manifest; no hard-brick/service restore validated; OTA path may wipe user data |
| Candidate offline validation | PASS | SHA, v4 structure, stock kernel identity, LZ4 ramdisk roundtrip, 4K alignment and retained 64 MiB image bound pass |
| Unlock capability | BLOCKED | OEM-support property blank, shell unlock-allowed 0, Settings key null; exact OnePlus CPH2411 `.640` gate/command not confirmed |
| Unsigned image acceptance | BLOCKED | Candidate has zero boot signature and no OEM AVB authorization; locked state is green |
| Temporary boot / return | BLOCKED | No exact-device proof `fastboot boot` is supported or accepted, or that return-to-stock behavior is safe |
| Native startup safety | BLOCKED | SELinux policy/init handoff and Linux thermal/charger monitoring are not validated on the target |

## Shortest defensible path

1. **Completed:** authorized Android-to-bootloader Fastboot transition and read-only capability capture. Fastboot reported `unlock_ability=false`; no OEM settings were changed.
2. Resolve a legitimate exact-CPH2411 unlock eligibility path and exact-model written unlock/recovery guidance. Maintain a separate data backup; assume unlock will wipe data.
3. Independently close target Linux safety gates: exact temporary-boot method and stock return; image/AVB acceptance; AURA init with vendor_boot/DT handoff and SELinux; usable thermal monitoring/abort; and tested diagnostic transport.
4. Obtain OnePlus/authorized-service guidance for recovery after a hard brick. The retained rollback OTA is not a service recovery method.
5. Only after those technical gates are met should a separate, concrete boot candidate/protocol review occur.

## Current blocker and next action

The read-only Fastboot check is complete. **No new physical action is currently justified:** unlock ability is false and the recovery, AVB, thermal and SELinux gates remain open. The next concrete work is to resolve official CPH2411 eligibility and service recovery and continue offline safety validation. No unlock, boot, flash, erase, slot, wipe, module, or hardware-control action is authorized by the completed read-only check.

Reports: [live preflight](AURA_PHASE16_LIVE_DEVICE_PREFLIGHT.md), [recovery verification](AURA_PHASE16_RECOVERY_VERIFICATION.md), [candidate validation](AURA_PHASE16_BOOT_CANDIDATE_VALIDATION.md), [Phase 15 physical-boot findings](AURA_PHASE15_PHYSICAL_BOOT_ENABLEMENT.md), [runbook](AURA_PHASE16_PHYSICAL_BOOT_RUNBOOK.md). Raw logs are under `../logs/AURA_Phase16_1_*20261209*`.
# Phase 16.2 live Fastboot addendum — 9 December 2026

Authorized read-only bootloader Fastboot queries returned `product=k6895v1_64`, bootloader Fastboot (`is-userspace=no`), `unlocked=no`, `secure=yes`, slot `b`, and `fastboot flashing get_unlock_ability` => `false`. The unsuffixed `partition-size:boot` response was blank. The phone was returned to Android and confirmed at OOS14 `.640`, locked/green, `_b`. No image was booted and no partition was modified. See [Phase 16.2 results](AURA_PHASE16_2_BOOTLOADER_RESULTS.md) and [`../logs/AURA_Phase16_2_BootloaderReadOnly_20261209.txt`](../logs/AURA_Phase16_2_BootloaderReadOnly_20261209.txt).

**Disposition remains NO-GO.** Do not attempt unlock while unlock ability is false and exact CPH2411 eligibility/recovery conditions remain unresolved. The user’s physical-operation authorization does not change these technical blockers.

## 2026-12-11 updated disposition

The prior locked/green and pre-unlock status in this report is historical: current read-only ADB says the CPH2411 is unlocked, Verified Boot orange, OOS14.0.0.640(EX01), slot `_b`. This removes the old unlock-state blocker but does not clear the boot test gates.

**Decision remains NO-GO for physical Linux boot or partition writes.** Candidate v0.3 passes structural/hash checks but contains a root console shell, leaves USB gadget unbound, reports thermal status unknown, has no signature block, and has no demonstrated exact-device AVB/handoff acceptance. `fastboot boot` previously returned `remote: unknown command`; the saved stock images are hash-valid but no hard-brick/service restore has been demonstrated. New evidence is in `../logs/AURA_NativeBoot_OfflineGateRefresh_20261211T2255IST.txt`.

Next technical work: build/review a shell-free PID1, prove a read-only USB/UDC diagnostic path and thermal/power behavior, resolve vendor_boot/DT/SELinux composition, and establish exact-device recovery before reconsidering hardware boot.
