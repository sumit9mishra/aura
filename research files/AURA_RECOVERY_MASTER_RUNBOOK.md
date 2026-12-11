# AURA Recovery Master Runbook — CPH2411 / OOS14 `.640`

**Status:** Preparation and evidence map only. No restore rehearsal has passed.  
**Current physical decision:** **NO-GO** for experimental boot/write.  
**Latest verified phone snapshot:** 10 December 2026, 05:36 IST; later ADB list empty.

This runbook consolidates exact artifact identity, confirmed recovery controls, and untested recovery assumptions. It does not authorize or execute a flash, erase, reboot, slot change, Fastboot/recovery transition, or boot-image test during this research mission.

## 1. Current baseline and integrity anchors

Read-only ADB last confirmed CPH2411 / project 21862 / MT6895, OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, kernel `5.10.198-android12-9-o-gde711a41f199`, slot `_b`, bootloader unlocked, orange Verified Boot, dm-verity enforcing and SELinux enforcing. The later ADB device list was empty; do not treat this as a fresh current-state check.

The Phase 16 recovery report records exact `.640` artifact hashes:

| Image | Bytes | SHA-256 |
|---|---:|---|
| `boot.img` | 67,108,864 | `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` |
| `vendor_boot.img` | 67,108,864 | `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` |
| `dtbo.img` | 3,006,464 | `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` |
| `vbmeta.img` | 8,192 | `8322c97fdc6c65dd8def8251148e89245fda3fd77c423096ba072a52e29ff9b7` |
| `vbmeta_system.img` | 4,096 | `ff65ac0d186c3960ad195e183e0d6572902c92fdf98e87f665db7650824930de` |

These hashes establish artifact identity relative to the saved OTA metadata; they do **not** prove that an arbitrary boot write is recoverable. Use [`AURA_PHASE16_RECOVERY_VERIFICATION.md`](AURA_PHASE16_RECOVERY_VERIFICATION.md) as the detailed source record. Do not overwrite source images or use cross-model artifacts.

## 2. Recovery controls: evidence versus assumption

| Mechanism | Evidence | Status |
|---|---|---|
| Stock Android boot | Device was operational in OOS14 `.640` at last ADB snapshot | **Confirmed at snapshot time** |
| Android USB/ADB | `adb` worked at 05:36 IST; later device list empty | **Confirmed then; currently disconnected** |
| Fastboot entry/return | Prior phase returned from Fastboot to Android without a write | **Confirmed historically; current entry not rechecked** |
| Standard RAM boot | `fastboot boot` previously returned `remote: unknown command` | **Unsupported by observed command response** |
| Bootloader unlock | Current device reports unlocked/orange | **Confirmed current snapshot** |
| `boot_b` stock restore | Exact `.640` `boot.img` exists; restore was not rehearsed | **Not tested** |
| A/B fallback to slot A | No evidence that `_a` is a pristine backup | **Unknown; never assume** |
| Hard-brick recovery / EDL | No complete verified service package or successful service recovery | **Unknown / not demonstrated** |
| Full device backup | No complete userdata, identity, `super`, recovery or init_boot backup established | **Unavailable as a complete restore set** |
| Hardware-key shutdown | OnePlus 10R manual states Power + Volume Up for about 10 seconds while powered on, then Power to turn on | **Documented user-level forced shutdown; not proof of bootloader/hard-brick recovery** |

Official user manual: [OnePlus 10R 5G manual](https://service.oneplus.com/content/dam/support/user-manuals/common/OnePlus_10R_5G_User_Manual_EN.pdf#page=79). AOSP explains generic bootloader unlock verification and trust state, not a device-specific recovery recipe: [AOSP bootloader locking/unlocking](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking), [Verified Boot device state](https://source.android.com/docs/security/features/verifiedboot/device-state).

## 3. Preflight for any future recovery session

Before any later device-changing session, a human operator must have physical access and confirm the displayed state. First run read-only identification and compare it with the baseline:

1. Confirm Android starts and the screen/battery/charging are stable.
2. Reconnect USB, approve ADB only if Android requests it, and verify the serial is not copied into a public/exported log.
3. Record `ro.product.model`, `ro.board.platform`, `ro.build.display.id`, `ro.boot.slot_suffix`, `ro.boot.verifiedbootstate`, `ro.boot.flash.locked`, `ro.boot.vbmeta.device_state`, SELinux mode and battery state.
4. Hash the exact recovery images from the retained `.640` directory and compare to the table above before considering a restore.
5. Confirm the target partition name and capacity through exact-device evidence. The OTA image's 64 MiB file size is not itself a live partition-capacity measurement.
6. Confirm Fastboot responds and that the selected partition/slot corresponds to the intended stock image. Do not infer `_a` is backup.
7. Keep the phone on reliable power and have a known physical exit/return procedure. Android setup and user data may be erased by rollback/reinstall procedures.

No live restore command is supplied here because the exact partition target, currently selected slot, bootloader behavior and recovery result have not been rehearsed together on this device. The old Fastboot report contains pre-unlock values and is historical; the fresh Section 1 snapshot supersedes those state values.

## 4. Abort handling for future experiments

The AURA image is not currently approved for physical boot. If a future gated session is separately approved, use only a previously validated return procedure for the chosen boot path. A test with no serial output, repeated reboot, no thermal data, watchdog uncertainty, unexpected module state or no known exit is a stop condition. The Android thermal service, USB gadget and watchdog are not independent recovery mechanisms until their behavior is validated under AURA.

The forced-shutdown key combination is a user intervention, not an automatic thermal cutoff or substitute for stock restoration. If it does not return the phone to a known state, stop. Do not improvise MediaTek download agents, exploit paths, cross-model firmware, alternate DTBOs or undocumented service procedures.

## 5. Gate before any persistent restore or AURA boot

All items must be evidenced and reviewed together:

- Exact device/partition/slot identity and matching image hashes.
- Reproducible candidate structure and exact stock-kernel identity.
- Protected target PID 1 and failure injection in ARM64/QEMU.
- Board-specific sensor values, freshness, normal policy and verified kernel cutoff/poweroff.
- Exact watchdog active state, timeout, LK handoff, ping and reset/close behavior.
- SELinux/vendor-init transition, module order and native USB diagnostics.
- A credible independent abort and a tested stock restore route; no assumption about A/B fallback.
- Separate execution authorization applicable to the intended device-changing action.

The current evidence does not pass these gates. See [physical readiness](AURA_PHYSICAL_BOOT_READINESS.md), [risk register](AURA_RECOVERY_AND_RISK.md), and the [Phase 16 prepared runbook](AURA_PHASE16_PHYSICAL_BOOT_RUNBOOK.md). No recovery or boot operation occurred in this checkpoint.

## Phase 4 state refresh — 10 December 2026

The read-only ADB capture at ../logs/AURA_Phase4_LiveReadOnly_20261210T060445Z.txt supersedes earlier notes that ADB was disconnected. At capture, the exact CPH2411/OOS14 .640 system was running on slot _b with bootloader unlocked and orange verified-boot state. The phone was not rebooted or changed during Phase 4.

The .640 recovery images remain hash-verified, but no AURA failure/restore path has been rehearsed. The 64 MiB historical Fastboot partition value is only a prior reference, and fastboot boot was previously reported as unsupported. Follow the Phase 4 emergency runbook; do not treat this master runbook as a flash recipe.
