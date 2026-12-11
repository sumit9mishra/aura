# AURA Recovery Readiness and Risk Register

**Checked:** 8 December 2026. The phone remains on the known-good, locked OOS14 `.640` baseline. No device writes or boot experiments were made.

## Recovery position

- Current Android is confirmed as `CPH2411_14.0.0.640(EX01)`, kernel `5.10.198-android12-9-o-gde711a41f199`, slot `_b`, locked/green verified boot.
- The workspace retains the CPH2411 OOS14 rollback OTA at `C:\AURA\Recovery\payload.bin` (about 6.48 GB), package metadata, `device-properties.txt`, `fastboot-vars.txt`, both partition-map captures and rollback properties. Firmware and source artifacts were preserved.
- The rollback metadata includes `wipe=1`, `POWERWASH=1`, and `SPL_DOWNGRADE=1`. Treat rollback/reinstall as potentially data-erasing. The package's `post-security-patch` says `2024-10-05`, while an auxiliary metadata field reports `2088-04-05`; the live Android property is `2024-10-05`. The auxiliary mismatch is unresolved and should not be used as evidence that the package is corrupt.
- Context records that the official rollback path previously succeeded, and the live `.640` baseline is now confirmed. This is not proof that every partition can be restored after a custom boot failure.
- A/B slots and a prior fastboot snapshot do not make slot switching a safe recovery plan. Current slot `_b` is evidence only; never infer that `_a` is spare or safe to modify.

## Risks

| Risk | Severity | Mitigation / gate |
|---|---:|---|
| Locked AVB rejects unsigned AURA image | Critical | No boot attempt. Find an OEM-signed path or obtain a future explicit change in instructions before considering any bootloader operation. |
| Wrong image/DTBO/slot or mismatched boot headers | Critical | Parse the exact `.640` image set and verify AVB metadata; never mix images from extraction directories without hash/provenance checks. |
| Incomplete vendor source checkout | High | Preserve the 9,812 deletion entries; use a separate fresh source copy only if later authorized. |
| OOS14 rollback can wipe user data | High | Keep verified backups and maintain a tested vendor recovery route before any later experiment. No rollback command is initiated here. |
| No user-visible display/console after kernel start | High | Plan early logging and board-specific console only after correct DT, clocks and boot arguments are established. |
| Native Linux may lack charging/thermal protections | Critical | No battery-intensive boot or charging experiment until a thermal/power/charger driver and safe limits are validated. |
| Android encrypted userdata or dynamic partitions get damaged | Critical | Do not read/write/mount phone partitions from Linux during early work; use disposable external/root media only if a future approved route exists. |
| Vendor radio/GNSS firmware/license uncertainty | High | Do not redistribute firmware; inventory exact files and terms before any use. |
| Market-data rights do not permit simulation | High | Obtain written license covering local backtest/paper use before ingesting exchange data; NSE policy explicitly restricts simulation use absent permission. |
| Real orders or target scans run accidentally | High | Paper mode/default deny; explicit scoped approvals, kill switch, immutable audit logs; no unauthorized targets. |

## Recovery gate before any later native-boot discussion

1. Confirm current Android baseline and store a serial-redacted log.
2. Verify a separate, known-good backup and recoverable official package provenance; do not rely only on a filename or local SHA list.
3. Reconcile boot, vendor_boot, DTBO, vbmeta and module images to one exact `.640` package.
4. Understand current AVB/rollback state and preserve the original boot chain. No partition or slot writes in this phase.
5. Require a separate explicit approval before any proposed action that unlocks, flashes, boots an image, changes a slot, wipes, or modifies the phone.

## Evidence

- [`logs/OOS14_ADB_Baseline_20261208_134617.txt`](logs/OOS14_ADB_Baseline_20261208_134617.txt)
- `Recovery/rollback-properties.txt`, `Recovery/rollback-partition-map.txt`, `Recovery/fastboot-vars.txt`
- [AOSP Verified Boot and rollback protection](https://source.android.com/docs/security/features/verifiedboot/verified-boot)

## Phase 15 update — 9 December 2026

The host-side Phase 15 work recovered the exact `.640` kernel's embedded kallsyms/export names and CRC tables. All 495 imports from the seven selected exact `.640` USB/Type-C modules match the built-in kernel or exact provider-module CRCs. This closes the earlier module CRC risk for that set only; it does not prove device-tree binding, module probe, USB role, gadget enumeration or safe physical operation.

The v0.3 initramfs and Android boot v4 candidate are reproducible and offline-validated, but remain **unsigned and not approved for physical boot**. The original stock boot signature is not valid for changed ramdisk content, and no OEM signature/AVB authorization was obtained. The currently recorded locked/green state is not a new live reading from Phase 15.

| Updated risk | Current status | Gate |
|---|---|---|
| Exact `.640` USB module ABI CRC mismatch | **Closed for seven-module set:** 495/495 imported CRC matches | Preserve exact hashes; any module substitution requires revalidation |
| Locked AVB rejects v0.3 | **Critical and present** | No physical boot unless an exact supported acceptance path is established and separately approved |
| Exact CPH2411 LK/DTBO selection | **Unknown**; entries 00/04/08 all simulated against base; no actual selection proof | Preserve stock DTBO/LK and do not manually select an overlay |
| Native SELinux policy under AURA PID 1 | **Unknown / critical**; policy is not loaded or disabled | Establish compatible policy and measured startup behavior before physical experiment |
| Thermal and charger protection without Android | **Unknown / critical**; config exists, target telemetry/policy not measured | Read-only target sensor and cooling inventory plus abort conditions required; never alter limits/current |
| CPH2411 `.640` temporary boot | **Unknown / critical** | Require exact-device written support evidence; do not assume `fastboot boot` works |
| Recovery after failed custom boot | **Partial / critical**; OTA is retained but no hard-brick or service restore path verified | Validate model/build-specific restoration with OnePlus/authorized service before any experiment |

The Phase 15 runbook lists separate approvals for bootloader/recovery entry, OEM-unlock setting, unlock/data wipe, temporary boot, partition writes/restore, slot changes, module insertion, gadget configuration and power/thermal writes. No Phase 15 device action occurred. See [Phase 15 physical boot assessment](AURA_PHASE15_PHYSICAL_BOOT_ENABLEMENT.md), [bootloader decision](AURA_PHASE15_BOOTLOADER_RECOVERY_DECISION.md), and [Phase 16 runbook](AURA_PHASE16_PHYSICAL_BOOT_RUNBOOK.md).

## Phase 16.2–20 update — 9 December 2026

- **Fastboot eligibility is a live blocker:** authorized read-only CPH2411 bootloader Fastboot returned `unlocked=no`, `secure=yes`, active slot `b`, and `fastboot flashing get_unlock_ability` = `false`. The handset was returned to Android and confirmed OOS14 `.640`, locked/green, `_b`. `partition-size:boot` without a suffix returned blank; an older exact-device capture records symmetric `boot_a/b` capacity 0x4000000, but no fresh suffixed read was made. Do not equate max-download-size to partition capacity.
- **No AURA physical test occurred:** no unlock, setting change, image boot, PID 1, partition write, module insertion, ConfigFS/sysfs write, or USB gadget action occurred. Android remained running at the end of the session. Hard-brick recovery is still not demonstrated.
- **Phase 19 progress:** a Debian 13 ARM64 configured minbase rootfs was built through signed Debian repositories, and an independent repeat had the same SHA-256 `27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b`. QEMU user-mode Bash, dpkg audit/architecture, systemd, udev and iproute2 checks passed. This is userspace emulation only; it is neither whole-machine kernel boot nor CPH2411 integration. Delivery and logs: [Phase 19 report](AURA_PHASE19_ROOTFS_IMPLEMENTATION.md), [artifacts](phase19-delivery/artifacts/), and `../logs/AURA_Phase19_*`.
- APT rejected a first package fetch when the SHA-256 differed from the signed repository index; the check was not bypassed. The successful build used Debian’s official HTTPS mirror and normal verification. The earlier failed logs and zero-byte intermediate outputs were preserved in `/home/sumit/AURA/experiments/phase19/`.
- **Phase 20:** exact stock overlays and config expose BOE NT37701A/Tianma ILI7838A and Synaptics S3910 family alternatives. The installed panel/touch variant and LK overlay selection remain unknown. See [Phase 20 status](AURA_PHASE20_DISPLAY_TOUCH_STATUS.md).

| Risk | Phase 16.2–20 status | Current mitigation/gate |
|---|---|---|
| Unlock eligibility | Historical pre-unlock row; CPH2411 later unlocked with owner confirmation and stock Android remained bootable (Phase 22) | Current unlocked/orange state confirmed by read-only ADB in Phase 28A.1; do not relock; this does not make custom boot safe |
| Locked AVB accepts modified v0.3 image | **No**; no OEM signature | Candidate remains offline only |
| Linux thermal protection/abort | **Unverified** | No phone boot until independent protection, bounded run and abort path are shown |
| SELinux/early PID 1 handoff | **Unverified** | Preserve SELinux enforcing; establish policy compatibility offline and by evidence |
| Hard-brick restore | **Unverified / critical** | Retained OTA is not a hard-brick method; obtain OnePlus/authorized-service route |
| Physical USB and display/touch | **Not tested** | Downstream of a safe native boot; preserve exact stock module/provider/DTBO selection |

## Current Phase22/23 update — 9 December 2026

Prior locked/green and unlock-ineligible entries are historical. OEM allowed and Fastboot eligibility became true. Owner physically confirmed supported flashing unlock; Fastboot unlocked=yes and stock Android .640/unlocked/orange/slot_b/SELinux Enforcing verified. Unlock metadata changed; userdata erase extent not independently audited. No explicit flash/erase/slot command was issued.

Standard fastboot boot was tested using the exact verified STOCK boot.img: download succeeded, boot returned unknown command. Returned to Android, boot_completed=1. This establishes no working standard temporary-boot route on the observed LK. Native AURA boot remains unattempted. Next candidate needs bounded fail-closed thermal/abort behavior plus a concrete boot_b restore protocol. Retained stock artifacts and functioning Fastboot support a potential restoration route, not a demonstrated hard-brick guarantee. OEM signature absence alone is no longer a locked-state blocker; actual unlocked acceptance is unknown. See AURA_ACCELERATED_EXECUTION_SUMMARY.md and Phase22/23 reports.

## Phase 28A update — 10 December 2026

No v0.4 physical candidate was built or approved. v0.3 reports thermal unknown but proceeds to a local root shell and indefinite retry; this lacks a demonstrated independent temperature cutoff. SELinux/vendor-init handoff remains unknown. Persistent boot_b restoration is plausible only while bootloader Fastboot works and has not been tested. These remain critical risks. Phase28B disposition: **NO-GO**. See `AURA_PHASE28A_PROTECTED_BOOT_PREPARATION.md`.

## Phase 28A.1 update — 10 December 2026

The live Android boot properties now resolve one prior risk: `ro.boot.dtbo_idx=0`, `ro.boot.dtb_idx=0`; the exact retained `.640` DTBO SHA-256 matches the recorded manifest, so overlay entry 0/base DTB entry 0 are confirmed as reported for this boot. This supersedes the earlier “active entry unknown” risk for the current boot only. Final OnePlus LK fixups and runtime FDT identity remain unverified.

| Risk | Phase 28A.1 evidence | Current status / gate |
|---|---|---|
| Active CPH2411 DTBO selection | Android boot property says entry 0; retained `.640` DTBO hash matches; entry 0 supports project 21862 | **Closed for reported index on current boot**; preserve stock DTBO/LK; final FDT fixups and active panel remain unknown |
| Native thermal telemetry | 51 Android thermal zones and 11 cooling devices present; all 102 shell `type`/`temp` reads denied; HAL readings differ from cached values | **Partly mapped, not native-validated**; candidate 00 maps LVTS and NTC/PMIC zones; exact root-native readable paths and continued values untested |
| Critical thermal fallback | Exact stock config has `THERMAL=y`, LVTS module, emergency poweroff delay 100 ms; candidate 00 has `soc_max_crit=116500 m°C`; stock Android has LVTS module loaded | **Conditional mechanism identified, not demonstrated under AURA**; must prove module probe, critical trip and actual poweroff/thermal response before relying on it |
| Watchdog handoff | Candidate DT has `mediatek,mt6895-wdt` at `0x1c007000`; stock config has `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y` and `CONFIG_WATCHDOG_OPEN_TIMEOUT=0`; `/dev/watchdog0` root-only. Android common 5.10 core conditionally auto-pings a running watchdog before userspace opens it. | **Critical / unknown**; exact `.640` MT6895 driver running-state flag, LK handoff, active timeout and AURA heartbeat/close behavior are unverified. No device open or AURA heartbeat test. |
| Physical USB diagnostic output | Android uses configured RNDIS+ADB; MTU3 UDC and role entries present; UDC state denied | **Android-only evidence**; AURA ConfigFS/gadget enumeration and console output untested |
| SELinux and early PID 1 | Android shell domain is enforcing; native boot policy/handoff not measured | **Critical / unknown**; no permissive/disable proposal and no phone change |
| Stock recovery after AURA boot failure | Exact `.640` OTA retained; standard `fastboot boot` previously returned unknown command; no persistent restore trial | **Critical / partial**; a boot_b stock restore may work while Fastboot remains reachable, but hard-brick recovery is not demonstrated |

Read-only preflight and static DTB tools passed 20 host unit tests. They do not test physical temperatures, watchdog timing, thermal shutdown, USB gadget behavior, or the bootloader. No AURA image was built/booted and no partition operation occurred. See [Phase 28A.1 results](AURA_PHASE28A1_ENGINEERING_RESULTS.md) and raw evidence `../logs/AURA_Phase28A1_*`.

**Current decision remains NO-GO for physical boot/write.** Next engineering gate is an isolated v0.4 with active-entry-00 thermal mapping, exact module dependency/load order, early watchdog handling, fail-closed monitor, and injected failure tests; then separately verify SELinux, poweroff and stock restoration readiness.

## Autonomous mission continuation — 10 December 2026

A separate host-side guard core now exists at `phase28a1-delivery/v04-prototype/aura_v04_guard.py`; **33/33 synthetic sysfs tests pass**. It is read-only and has no real shutdown/reboot or watchdog action. No production temperature thresholds were selected. It does not clear any physical-boot risk above. No v0.4 initramfs, boot image, QEMU run, or phone operation occurred. The current build-session blocker is missing accessible AArch64 compiler/QEMU tooling and prior `Wsl/E_ACCESSDENIED`; no security control was bypassed.

**Current next gate:** exact `.640` vendor thermal/init/watchdog inspection, supported Debian build access, target PID 1 implementation and QEMU fault testing. Physical boot/write stays **NO-GO** pending independently validated thermal protection, watchdog/abort, SELinux/vendor init, native diagnostics and stock recovery.

### Watchdog source refinement — 10 December 2026

Android common 5.10 `watchdog_dev.c` has pre-userspace ping handling for a watchdog the registered driver reports as already running. The retained `.640` config enables `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y` and sets `CONFIG_WATCHDOG_OPEN_TIMEOUT=0`, so the core may maintain such a watchdog indefinitely until userspace opens it. This could improve PID 1 handoff only if the exact MT6895 driver and LK state meet the core's assumptions. The exact driver behavior, live timeout, and boot-running flag have not been verified; `/dev/watchdog0` remains unopened. Source: [Android common 5.10 watchdog core](https://android.googlesource.com/kernel/common/%2B/refs/tags/android12-5.10-2024-05_r8/drivers/watchdog/watchdog_dev.c); see also [watchdog parameter documentation](https://docs.kernel.org/watchdog/watchdog-parameters.html).

### Exact stock module/live binding follow-up — 10 December 2026

The exact `.640` vendor_boot ramdisk contains `mtk_wdt.ko`; its `modules.dep` entry has no dependencies and its `modules.load` position is 15. All 29 imported symbol CRCs match the exact stock kernel and its `vermagic` matches the running release. The module is loaded in Android and `watchdog0` is bound to `1c007000.watchdog` through `mtk-wdt`. The DT node contains both `mediatek,mt6895-wdt` and legacy `mediatek,mt6589-wdt`, while the module alias list includes the latter. Printable symbols/strings confirm watchdog timeout/start and reset-controller code is present, but not which reset match data is used. Upstream comparison source shows a plausible path that detects a boot-running watchdog, starts/retimes it in probe, and may rely on the generic core to ping it before userspace opens it. The exact `.640` source revision is absent locally; the public OnePlus MT6895 source branch is Ace Race/Android 12.1, so this behavior is not confirmed for `.640`. This resolves driver artifact/load/binding availability only; it does **not** establish the pre-running flag, live timeout, LK ownership, timeout/ping/close behavior or safe AURA handoff. Device state/timeout were not readable as shell and `/dev/watchdog0` was not opened. Evidence, hashes and the 40/40 host test run are recorded in `AURA_PHASE28A1_ENGINEERING_RESULTS.md` and its referenced evidence files. Recovery/physical boot stays **NO-GO**.


## Phase 28A.1.1 live baseline refresh — 10 December 2026

Fresh read-only ADB confirmed the stock `.640` Android 14 baseline on CPH2411, slot `_b`, bootloader unlocked/orange, SELinux enforcing, battery 100%/full at 23.4 C. No reboot, Fastboot/recovery transition, root action, watchdog open, module insertion, hardware control write or partition operation occurred. Evidence is sanitized and serial/IMEI-free: `../logs/AURA_Phase28A1_ReadOnlyRefresh_20261210.txt`, SHA-256 `B7D6D5783CD9B52246652F36291C28D7C18B7EE3EA74AB03F3B73ECD8D72C85E`.

The refresh saw 51 thermal zones, 11 cooling devices, loaded `mtk_wdt`, a root-only watchdog device, restricted pstore and no `/proc/last_kmsg`. This improves current-state confidence only; it does not verify crash-log readability, independent abort, or recovery from a failed experimental boot. Android Thermal HAL readings and its severity thresholds are not raw Linux limits. The static thermal module chain is now mapped, but freshness, native cutoff and poweroff are unproven. The host-only supervisor prototype and 84/84 simulated tests do not change recoverability. **Physical boot and persistent write remain NO-GO.** See `AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md`.


## EROFS inventory and disconnected-ADB update — 10 December 2026

The verified `.640` vendor/odm/my_product images have EROFS superblocks and match their manifest hashes, but the local read-only inventory tool intentionally refuses to parse that filesystem. No image was modified or expanded. This does not improve stock restoration or hard-brick recovery readiness. The subsequent read-only `/vendor`/`/odm` filename scan found no attached ADB device; last verified stock phone state remains the Section 48 05:36 snapshot. No recovery action or phone change occurred. New host suite 98/98 passes, but all hardware recovery gates remain open. **Physical boot/write remains NO-GO.**

## Current Phase 28A.1 checkpoint — 10 December 2026

The latest exact OOS14 `.640` EROFS inspection confirms the retained vendor, ODM and my_product hashes and captures init, USB, thermal, VINTF, fstab and SELinux evidence. The new boot candidate is an offline unsigned boot v4 artifact built from the exact stock kernel; it is under the reported 64 MiB partition size but has not been booted or AVB-validated. No partition or phone state changed.

**Current critical risks and gates:**

- Thermal policy: vendor thermal configs are encoded; ODM high-temperature integers lack units/sensor domain; the charging file under project path 21862 says `PROJECT:=21642`. Do not transfer these values into AURA limits.
- Sensor freshness: available OnePlus CPH2411 `.500` source shows synchronous LVTS register reads but is not exact `.640` source. Exact `.640` module ABI evidence does not prove its run-time behavior or AURA module loading.
- Watchdog: `.500` driver source can reprogram/ping an already-running watchdog at probe. Exact `.640` runtime timeout and LK handoff remain unknown; AURA backend stays disabled.
- Candidate: production policy is disabled so PID 1 intentionally safe-halts; candidate lacks Debian rootfs/systemd and signature/AVB acceptance evidence. It is not approved for physical use.
- Recovery: exact stock boot image and partition size are hash-checked, but a restore write, slot fallback, or hard-brick recovery has not been rehearsed. Fastboot temporary boot was previously rejected as unknown command.

Physical boot remains **NO-GO**. Read-only evidence is in `AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md`, `AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`, and `logs/AURA_Phase28A1_ReadOnlyADBRefresh_20261210_081337.txt`.

## Phase 28A.1.2 risk update — 10 December 2026

Latest read-only ADB remains on the unlocked/orange OOS14 `.640` baseline with active slot `_b`; no additional phone action occurred. Sanitized log: `../logs/AURA_Phase28A1_LiveBaselineReadOnly_20261210T041046Z.txt` (SHA-256 `9457d79710c37289dc68e5b20f7f2324dc1f5fc2d92a89a5f45812b3f6db2aad`). Exact stock image and candidate hashes were rechecked; Phase 12 initramfs remains unchanged.

The thermal framework path is no longer wholly unknown: stock `.640` `temp_show` synchronously calls the zone provider callback per sysfs read, verified against function bytes in the raw image. The read callback does not ensure fresh hardware sampling; `board_temp.ko` can return 25 C when its prior-value field is zero, while active zone mapping and cache semantics remain unknown. This increases confidence about framework behavior but **does not reduce the physical boot risk**. Production thermal policy remains disabled.

New host app/service prototypes passed 19/19 tests. They add no device protection: Guardian is a policy model, no hardware thresholds or shutdown backend are enabled, and no phone hardware control was touched. The existing watchdog, abort, SELinux/init, USB and stock-restore risks remain open. **Physical boot remains NO-GO.**



## Phase 28A.1.3 risk update - 10 December 2026

A fresh read-only ADB snapshot identifies project 21862 / `ossi`; this is distinct from the MT6895-Mainline qqcandy DTS projects 21143/22801. The peer DTS is not safe to use as CPH2411 board data. Its project README says it embeds its own initramfs and forces `/xinit`; external header-v4 ramdisk delivery is explicitly unverified. Therefore the v0.4 boot-v4 package structure still does not prove runtime ramdisk acceptance.

Android ThermalHAL is readable, while ADB shell reads of raw thermal-zone/cooling attributes are denied. UDC and role-switch names are visible, but ConfigFS gadget is absent and pstore/Type-C listings are denied. `/dev/pmsg0` is write-only to the shell. These gaps leave the native telemetry and independent abort channel unproven. The peer DTS's watchdog bring-up/reset comments add caution but are not CPH2411 evidence.

Host test reruns pass 98/98 and 19/19; no new QEMU or device boot occurred. Physical boot remains **NO-GO** pending CPH2411-specific DT/initramfs composition, credible thermal protection, watchdog/abort, SELinux handoff and a rehearsed stock restoration route.

## Phase 28A.1.4 offline execution evidence - 10 December 2026

The full Debian acceptance run passed native C host/AArch64 tests, generic ARM64 QEMU PID 1 cases, reproducible initramfs generation and candidate structural packaging. It did not test the OnePlus device. The candidate has no OEM signature and no AVB acceptance is claimed; no physical recovery path was exercised. These results do not reduce the open recovery risks. Keep physical boot **NO-GO** until exact-device thermal protection, watchdog/abort behavior, ramdisk acceptance, SELinux/native init and a tested stock restoration route are established. Full run log: ../logs/AURA_Phase28A1_ResumeEngineering_20261210T052610Z.txt.


## Phase 28A.1.4 publication follow-up - 10 December 2026

The native build outputs and production initramfs were copied into C:\AURA and all 12 SHA256SUMS checks passed. This was host-side artifact publication only; it does not validate device boot, AVB, shutdown, or restoration. Physical boot remains **NO-GO**. Publisher evidence: ../logs/AURA_Phase28A1_PublishV04Artifacts_20261210T055052Z.txt.

## Phase 4 live-state and recovery-risk update — 10 December 2026

The latest sanitized read-only ADB snapshot supersedes older device-state rows: the phone currently reports OOS14 .640, slot _b, bootloader unlocked, Verified Boot orange, dm-verity enforcing and SELinux Enforcing. It is operational in Android at the captured time; this is not proof of recovery after a failed AURA kernel handoff.

Exact .640 OTA artifacts and v0.4 candidate integrity checks still pass. No complete userdata/identity/calibration/super/recovery dump, authenticated MediaTek service recovery package or restore rehearsal exists. Historical fastboot boot returned remote: unknown command; A/B slot fallback is not proven. Therefore the newly unlocked state does not reduce the key recovery risk enough to authorize a physical boot.

Phase 4 restoration and emergency stop boundaries are in 25_Phase4_Physical_Hardware_Validation/08_Recovery_Engineering/AURA_PHASE4_RECOVERY_VALIDATION.md and 13_Phase5_Boot_Runbook/AURA_PHASE5_EMERGENCY_RESTORATION_RUNBOOK.md. No boot, flash, slot change, or watchdog operation occurred.

## 2026-12-11 physical boot risk refresh

Current CPH2411 is unlocked/orange on OOS14.0.0.640, slot `_b` (read-only ADB). The retained stock `.640` boot-chain artifacts hash-match their OTA manifest. The v0.3 candidate is unsigned and starts an interactive root shell if its console path is available; its USB gadget and thermal paths are not active/validated. Exact-device `fastboot boot` was reported as unknown, and hard-brick/service restoration is not demonstrated. Therefore a failed persistent boot write could leave no proven host-side recovery route. Physical boot stays NO-GO; preserve the stock OTA files and do not test v0.3.
