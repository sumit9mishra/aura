# AURA Phase 4 — Recovery Validation

## Confirmed assets and state

The exact `.640` OTA-derived `boot.img`, `vendor_boot.img`, DTBO and AVB metadata were previously rehashed against the retained OTA manifest. The stock boot and vendor_boot are each 67,108,864 bytes; DTBO is 3,006,464 bytes. Their hashes are recorded in [`AURA_PHASE16_RECOVERY_VERIFICATION.md`](../../AURA_PHASE16_RECOVERY_VERIFICATION.md). A full userdata, identity/calibration, `super`, `recovery` or `init_boot` backup and a verified MediaTek service package are not established.

Phase 4's live ADB snapshot supersedes older boot-state notes: the phone now reports bootloader unlocked and Verified Boot orange on the `.640` Android system, active slot `_b`. Current Android and host artifacts are confirmed; restoring Android after an AURA boot failure is not.

## Recovery route assessment

- **Android boots / ADB works:** current observed state only.
- **Normal Fastboot entry and return:** historically returned to Android without a write; does not prove recovery after a bad kernel handoff.
- **Temporary `fastboot boot`:** exact-device history says unsupported (`remote: unknown command`). No successful RAM boot path is demonstrated.
- **Stock boot restore:** exact boot images exist, but no restore command was rehearsed; no persistent write is included in Phase 4.
- **A/B fallback:** slot `_a` is not proven pristine or equivalent. Do not assume fallback.
- **Hard brick / MediaTek BROM or service restore:** no authenticated, tested CPH2411 service recovery was found. Qualcomm MSM/EDL packages are not applicable to MT6895.
- **Forced power off:** the official user manual's button sequence is for a responsive handset only; it does not restore a lost boot chain.

**Result:** G16 PARTIAL; G17 BLOCKED. Exact firmware integrity is a necessary precondition but is not recoverability. No physical boot/write should proceed while the only path after an early boot failure is uncertain.

Official manual: [OnePlus 10R 5G user manual](https://service.oneplus.com/content/dam/support/user-manuals/common/OnePlus_10R_5G_User_Manual_EN.pdf#page=79). AOSP general unlock/Verified Boot behavior is not a CPH2411 restore guarantee: [bootloader locking/unlocking](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking), [Verified Boot device state](https://source.android.com/docs/security/features/verifiedboot/device-state). See the [restoration runbook](../13_Phase5_Boot_Runbook/AURA_PHASE5_EMERGENCY_RESTORATION_RUNBOOK.md).
