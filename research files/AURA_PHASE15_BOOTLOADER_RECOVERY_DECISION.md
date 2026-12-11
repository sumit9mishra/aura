# AURA Phase 15 — CPH2411 Bootloader and Recovery Decision

**Status:** Decision blocked; no boot path was executed. The current OOS14 `.640` baseline remains unchanged according to recorded evidence. This phase did not query or interact with the phone.

## Decision summary

There is **no currently verified, low-risk route to the first physical AURA boot**. AOSP unlock behavior and exact-device community development make ordinary CPH2411 unlocking plausible, but OnePlus has no located CPH2411/`.640` official unlock procedure; current OEM unlock eligibility was not confirmed. More importantly, exact-device `fastboot boot` support, unlocked acceptance of this modified v4 image, recovery after an image failure, and an authorized service recovery route remain unproven.

The `.640` candidate v0.3 is structurally valid offline but contains a modified ramdisk, no original GKI boot signature and no OEM AVB authorization. The current locked/green trust chain is expected to reject it. Do not test it on the phone.

## Evidence already established

- Recorded live baseline (8 Dec 2026): Indian CPH2411 / OP5566L1, OOS14.0.0.640(EX01), Android 14, active slot `_b`, bootloader locked, AVB green. This phase did not remeasure it.
- The recorded Android properties had blank `ro.oem_unlock_supported`, `settings get global oem_unlock_allowed = null`, and `sys.oem_unlock_allowed = 0`. Those values do not establish that the UI toggle is absent, but do not confirm availability either.
- Existing exact-device community material and ROM development point to `fastboot flashing unlock` as the likely ordinary command. This is community corroboration, not a OnePlus CPH2411 `.640` guarantee. AOSP documents an unlock-ability check and on-device confirmation; it also requires a factory reset on successful unlock.
- No Indian CPH2411 token/account/SIM-unlock/waiting requirement was found. OnePlus's unlock-token article covers a different set of models and is not evidence for this device.
- No exact CPH2411 proof was found that bootloader `fastboot boot` works, or that an unlocked bootloader accepts this unsigned boot-v4 image without the original signature. Unlocking does not prove rollback floors or acceptance policy.
- The official OOS14 `.640` OTA payload and reconstructed partition images are preserved and hash-verified. They can support restoration only if the phone can reach a supported Android/recovery workflow. They are not a complete raw-device backup, verified hard-brick recovery kit, or service-authorized MediaTek restore package.
- No public, authenticated CPH2411 MediaTek preloader/BROM user recovery route was established. Use OnePlus India/authorized service if the early boot chain or recovery is lost; Qualcomm EDL/MSM packages do not apply to MT6895.

For device/model/package detail, see [Phase 15 bootloader and custom boot research](AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md), [unlock readiness](AURA_BOOTLOADER_UNLOCK_READINESS.md), [recovery risk register](AURA_RECOVERY_AND_RISK.md), and [Phase 14 candidate validation](AURA_PHASE14_OFFLINE_BOOT_IMAGE_IMPLEMENTATION.md).

## Three decision paths

### Path A — preferred only if exact support is confirmed

**Official unlock followed by non-persistent temporary boot**, but only if OnePlus or a credible exact-device maintainer confirms CPH2411 `.640` bootloader eligibility, temporary boot behavior, acceptance of the modified v4 image, and a practical return-to-stock method.

- **Prerequisites:** verified user-data backup; written confirmation of the exact Indian CPH2411; unlock gate known; verified image/partition set; validated recovery path; approved thermal, SELinux, USB and DT prerequisites; final user approval.
- **Expected behavior:** successful unlock changes Verified Boot state and wipes user data. A supported temporary boot would avoid a persistent boot-partition write, but can still hang or damage data if kernel/vendor interfaces are wrong.
- **Evidence quality now:** PARTIAL for ordinary unlock; UNKNOWN for temporary boot and modified-image acceptance.
- **Recoverability:** not established beyond Android-accessible official rollback/reinstall. No guarantee after early boot/recovery failure.
- **Stop conditions:** absent OEM unlock gate; no exact temporary-boot evidence; any ambiguity in stock package, signature state, DT selection, thermal or recovery readiness.
- **Approval required:** entering bootloader; viewing or changing OEM unlock; unlocking (destructive wipe); any temporary image boot.

### Path B — persistent boot-partition experiment

**BLOCKED.** Do not use unless exact CPH2411 partition targets, slot state, AVB behavior, `.640` restore artifacts and independent recovery are proven and the user explicitly accepts the risks. An A/B inactive slot is not a guaranteed spare.

- **Prerequisites:** all Path A evidence plus complete verified stock restore set and rehearsed recovery for the exact model/firmware/slot; separate written approval for each persistent write.
- **Risks:** bootloop, no display/console, loss of Android recovery, AVB/rollback rejection, data loss, possible service-only recovery. Do not alter vbmeta, DTBO, vendor_boot, LK, preloader, modem or calibration as a shortcut.
- **Approval required:** any flash or partition write, slot switch, vbmeta/boot-chain change, wipe or restore operation.

### Path C — current disposition

**BLOCKED pending evidence.** Preserve locked OOS14 `.640`; do not boot or flash v0.3.

- **Exact missing evidence:** official/credible CPH2411 `.640` unlock eligibility; temporary-boot support; unlocked acceptance of unsigned modified boot-v4; safe abort/return-to-stock behavior; complete boot/recovery recovery path; final USB/thermal/SELinux readiness.
- **Shortest evidence route:** obtain written model/build-specific confirmation from OnePlus India or the exact-device maintainer. A future read-only phone baseline or bootloader query requires a separately approved physical session. Do not infer support from generic OnePlus or other MediaTek models.
- **Data loss:** any unlock must be treated as a complete factory reset. Preserve independent backups before any later decision.

## OEM signing route

No OnePlus developer/beta program, user-supplied kernel signature, custom GKI signing service or OEM-authorized route for user-built Linux components was found in the existing research. The original boot image carries a 4096-byte signature; modified ramdisk contents invalidate it. Do not copy that signature onto AURA data. The v0.3 candidate is unsigned and offline-only.

## `.640` baseline impact

The baseline advantage is that the handset is recorded as booting a known `.640` build and the matching OTA artifacts are retained. The baseline does not remove AVB, establish unlock/temporary-boot support, reset rollback floors, make slot `_a` safe, or provide a hard-brick recovery route. Do not switch back to OOS15 or reconsider OOS14 as the current research baseline.

## Sources

- [AOSP bootloader locking and unlocking](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking)
- [AOSP device boot states](https://source.android.com/docs/security/features/verifiedboot/device-state)
- [AOSP Verified Boot and rollback protection](https://source.android.com/docs/security/features/verifiedboot/verified-boot)
- [OnePlus India unlock-token article](https://service.oneplus.com/in/search/search-detail?id=op588) — not a CPH2411 procedure
- [OnePlus India warranty policy](https://www.oneplus.in/support/warranty-policy) — exact unlocked-device warranty result remains unsettled
- [OnePlus India CPH2411/CPH2423 `.640` package thread](https://community.oneplus.com/thread/1733980920295194629)
- [Exact-device community ROM maintainer instructions](https://github.com/Oneplus-10R/releases) — community evidence only
