# AURA Phase 16.1 — Recovery and Unlock Verification

**Date:** 9 December 2026  
**Result:** Stock reference artifacts rehash cleanly. Recovery after a failed experimental boot remains **unverified**; no device action was taken.

## Phase 16.2 live Fastboot addendum

The exact handset's read-only Fastboot response is now recorded: `unlocked=no`, `secure=yes`, current slot `b`, and unlock ability `false`. It returned to the confirmed stock `.640` Android state. No Fastboot write or boot command was used. The prior recovery conclusion is unchanged: successful return to Android from Fastboot is confirmed, but no hard-brick or MediaTek service restore procedure has been verified. See [Phase 16.2 report](AURA_PHASE16_2_BOOTLOADER_RESULTS.md) and [`../logs/AURA_Phase16_2_BootloaderReadOnly_20261209.txt`](../logs/AURA_Phase16_2_BootloaderReadOnly_20261209.txt).

## Exact `.640` artifact recheck

Raw evidence: [`../logs/AURA_Phase16_1_RecoveryArtifactRecheck_20261209.txt`](../logs/AURA_Phase16_1_RecoveryArtifactRecheck_20261209.txt). All listed files match the saved OTA target manifest byte lengths and SHA-256 values:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `boot.img` | 67,108,864 | `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` |
| `vendor_boot.img` | 67,108,864 | `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` |
| `dtbo.img` | 3,006,464 | `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` |
| `vbmeta.img` | 8,192 | `8322c97fdc6c65dd8def8251148e89245fda3fd77c423096ba072a52e29ff9b7` |
| `vbmeta_system.img` | 4,096 | `ff65ac0d186c3960ad195e183e0d6572902c92fdf98e87f665db7650824930de` |
| `vbmeta_vendor.img` | 4,096 | `54918121294786439b687e731cdf400162f44717a2d753d9b4a6028a90407cff` |
| OTA `payload.bin` | 6,481,355,148 | `547139502ccef49f77160dc23314cce2b1b37ab5353f70bb6ccd3b0458dfa6e8` |

This verifies artifact integrity/provenance relative to the retained OTA metadata. It does not demonstrate a working restore path. The reconstructed boot image's 64 MiB length is the saved OTA image target size, **not** a live-read partition capacity. The existing record says the package rollback flow includes wipe/powerwash/downgrade markers, and user data must be presumed at risk.

The Windows Recovery tree does not contain a complete device backup or a verified MediaTek hard-brick/service restore package. It lacks `super.img`, `recovery.img`, `init_boot.img`, userdata and identity dumps. The retained OTA is useful only through a compatible recovery workflow that still functions; a dead/locked boot chain cannot be assumed recoverable from it. Slot `_a` is not a proven fallback.

## Bootloader route evidence

- **Confirmed for this phone:** currently locked, green verified boot, `ro.oem_unlock_supported` blank, `sys.oem_unlock_allowed=0`, global `oem_unlock_allowed=null`. This read-only observation does not say whether Developer Options exposes the toggle or whether the bootloader will unlock.
- **AOSP behavior, generic:** when a device implements unlock, `fastboot flashing unlock` is gated by unlock ability, requires on-device confirmation and should factory-reset user data. A locked device verifies loaded images against its OEM trust root. [AOSP unlock requirements](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking), [AOSP device state](https://source.android.com/docs/security/features/verifiedboot/device-state).
- **Exact CPH2411 `.640` process:** not documented by an official OnePlus instruction located in this investigation. AOSP guidance is not proof the handset implements the command or has its unlock gate available. The old generic/community commands in previous notes are not an approved procedure.
- **Temporary boot:** exact CPH2411 bootloader support for `fastboot boot`, acceptance of this v4 candidate, and return-to-stock behavior are unknown. No Fastboot variables were queried because doing so requires a separately approved reboot into bootloader mode.
- **AVB:** the delivered AURA image has a v4 header but zero boot signature bytes and no OEM AVB authorization. Under AOSP’s locked-state model it cannot be expected to boot unless accepted by an authorized trust path. Unlocking generally relaxes verification under AOSP, but that does not prove this OnePlus bootloader will accept this image or boot method. No custom-key path is established for this model.
- **Community evidence:** an unofficial shared Android ROM thread exists for 10R/Ace devices ([XDA thread](https://xdaforums.com/t/shared-lineageos-unofficial-10r-ace.4718351/)); this establishes Android ROM activity only. It does not establish native Linux support, the correct CPH2411 `.640` unlock recipe, temporary boot, or recovery guarantees. OnePlus’s community has published exact CPH2411 `.640` OTA package references, useful for the stock reference set, but that is not bootloader authorization ([OnePlus Community OTA index](https://community.oneplus.com/thread/1733980920295194629)).

## Conclusion

Keep the phone locked. No exact safe procedure for unlocking, temporary-booting AURA, or restoring after a failed kernel handoff is verified. Before an unlock decision, obtain model/build-specific written OnePlus or trusted maintainer guidance and a credible recovery/service route, assume a factory reset, and complete a separate personal data backup. The next requested action is only a separately approved **read-only bootloader capability check**; it is not approval to unlock or boot an image.

## 2026-12-11 state correction and recovery gate refresh

The 2026-12-09 locked/green handset statements above are historical and superseded. Current read-only ADB reports CPH2411 / OP5566L1, OOS14.0.0.640(EX01), Android14, slot `_b`, `ro.boot.flash.locked=0`, Verified Boot `orange`, and `vbmeta.device_state=unlocked`.

The exact retained `boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vbmeta_system`, and `vbmeta_vendor` artifacts still match the saved `.640` OTA partition manifest. This is artifact-integrity evidence only. The workspace still lacks a demonstrated hard-brick/service restore and a complete device backup; the retained OTA is not proven as recovery from a failed custom kernel handoff. Historical exact-device Fastboot reported `remote: unknown command` for `fastboot boot`, so no temporary boot fallback is established. Persistent writes are not approved by this gate refresh, and no device-changing action was taken. Evidence: `logs/AURA_NativeBoot_OfflineGateRefresh_20261211T2255IST.txt`.
