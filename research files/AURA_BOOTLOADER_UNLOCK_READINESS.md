# CPH2411 Bootloader Unlock Readiness

**Checked:** 8 December 2026  
**Current baseline:** CPH2411 / OP5566L1, OOS14.0.0.640(EX01), Android 14, locked / AVB green, active slot `_b`. Existing device logs only; no Fastboot/recovery entry or setting change was performed.

## Decision status: not ready for an unlock decision

The standard unlock path is **strongly indicated but not officially confirmed for this exact Indian CPH2411 and `.640` bootloader**. A current community ROM maintainer explicitly tells 10R users to unlock using `fastboot flashing unlock`; an exact-model community user report also exists. OnePlus has no CPH2411-specific public unlock procedure in the sources reviewed, and the handset's OEM-unlock UI/gate was not verified. More importantly, a factory restore after a failed modified boot is not yet established: the retained `.640` OTA is now internally verified but is not a validated hard-brick/service restore path, and `fastboot boot` is unknown.

## Evidence and confidence

| Question | Finding | Confidence |
|---|---|---|
| Exact current state | Existing read-only ADB records show `CPH2411`, `OP5566L1`, OOS14 `.640`, locked / green AVB and slot `_b`. | High for captured state |
| OEM unlocking UI | `ro.oem_unlock_supported` was blank, `settings get global oem_unlock_allowed` returned `null`, and `sys.oem_unlock_allowed` was `0`. No UI inspection was recorded. These properties do not establish that the UI option is absent or that bootloader unlock is impossible. | Unknown |
| Standard command | AOSP documents `fastboot flashing unlock` after the device reports unlock ability and the user confirms on-device. The current unofficial 10R maintainer README names the same command. It has not been run. | Strongly indicated; not device-tested |
| CPH2411 eligibility | Community development and reports indicate ordinary India CPH2411 units can be unlocked. No official OnePlus CPH2411 `.640` guarantee was found. | Likely, not confirmed |
| Token/account/SIM/wait | No India CPH2411 token, account binding, carrier SIM unlock or waiting period was found. OnePlus's token article concerns separately listed models and does not establish a CPH2411 process. Absence of a located requirement is not proof none exists. | Unknown / no evidence found |
| Data wipe | AOSP specifies a factory data reset during unlock transition. Assume full user-data loss. | High |
| Temporary boot | Exact CPH2411 `fastboot boot` support is unknown. | Unknown |
| Recovery | The official OOS14 rollback OTA is retained and the phone boots `.640`; no validated fastboot restore set or hard-brick MediaTek recovery path is in evidence. | Partial |

## Consequences and risks

- **Data:** expect complete wipe at unlock; backup and restore must be verified before any later decision.
- **Verified Boot:** AOSP describes a distinct unlocked state and warning. Unsigned/custom images do not have the current locked/green trust guarantee. Play Integrity, banking/enterprise apps, DRM and protected content may be affected; exact app behavior is not guaranteed.
- **OTA:** OnePlus gives no CPH2411 guarantee for OTA behavior after unlock or custom boot changes. A stock OTA can overwrite a custom kernel or change vendor/boot compatibility; a custom ROM follows its maintainer's OTA process.
- **Warranty:** OnePlus India's public policy excludes some software-related damage/improper operation but does not clearly state that unlock alone automatically voids every hardware claim. Get written, India-specific support guidance; community anecdotes are not a warranty ruling.
- **Rollback:** AVB metadata in the extracted image set shows rollback-index fields of zero, but this is not the device's persistent rollback floor. Those tamper-evident floors and bootloader policy remain unknown. Unlocking does not promise that older boot/vendor firmware will later be accepted.
- **A/B slots:** The active `_b` slot does not make `_a` a safe experiment slot. The maintainer's ROM instructions flash boot-related images to both slots. Slot state, retry counters, firmware and rollback behavior are not a recovery guarantee.
- **Image mismatch:** wrong `boot`, `vendor_boot`, DTBO, vbmeta, kernel, ramdisk or firmware combinations can leave the device in a boot loop, remove display/input, break Android recovery or require service. Do not disable AVB using generic recipes or relock a modified chain.
- **Modem/calibration:** this OTA target set is not a device-specific NVRAM/calibration dump. Do not touch preloader, modem, NVRAM or other critical MediaTek partitions as an experiment.

## Recovery reality

1. **Android still works:** the user-retained official CPH2411 `.640` rollback OTA can serve as a stock package in an Android/recovery workflow supported by OnePlus. OnePlus's rollback guidance warns that user data is erased. This is not proof it can repair a modified boot chain or restore a phone that cannot enter Android/recovery.
2. **Recovery/Fastboot still works:** no complete, verified, fastboot-ready `.640` restore workflow was confirmed. The extracted OTA partition images are not a ready-to-run service bundle.
3. **Early boot chain/MediaTek BROM is damaged:** use OnePlus India support/authorized service. No public, independently validated CPH2411 user recovery agent or authenticated download-agent procedure was found. Qualcomm EDL/MSM tools are not applicable to MT6895.

The `.640` baseline advantage is a known, currently booting reference and retained matching OTA. It does not make unlocking safer, remove AVB, settle rollback floors or create a hard-brick recovery route.

## Before an eventual decision

Do not decide until the gates in [`AURA_UNLOCK_DECISION_CHECKLIST.md`](AURA_UNLOCK_DECISION_CHECKLIST.md) are satisfied or explicitly accepted. The immediate no-change check is visual inspection of the OEM-unlocking entry, without enabling it. A visible toggle is not the bootloader's `get_unlock_ability` result and does not guarantee a successful unlock.

## Sources

- [AOSP lock/unlock behavior](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking)
- [AOSP verified-boot device states](https://source.android.com/docs/security/features/verifiedboot/device-state)
- [AOSP AVB and rollback protection](https://source.android.com/docs/security/features/verifiedboot/verified-boot)
- [OnePlus India unlock-token article](https://service.oneplus.com/in/search/search-detail?id=op588)
- [OnePlus India warranty policy](https://www.oneplus.in/support/warranty-policy)
- [OnePlus India rollback package thread](https://community.oneplus.com/thread/1733980920295194629)
- [Maintainer's current unofficial ROM instructions](https://github.com/Oneplus-10R/releases)
- Existing records: [`AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md`](AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md), [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md), [`AURA_RECOVERY_AND_RISK.md`](AURA_RECOVERY_AND_RISK.md).

## Phase 16.2 update — live bootloader gate

The earlier Android-property-only finding is superseded by a read-only bootloader query on 9 December 2026: `fastboot flashing get_unlock_ability` returned `unlock_ability is false`. Fastboot also reported `unlocked=no`, `secure=yes`, product `k6895v1_64`, and slot `b`. This confirms unlock is **not currently eligible** under the bootloader's reported gate. It does not prove that CPH2411 lacks the OEM-unlock feature permanently; Settings eligibility, carrier/account policy, OnePlus support, and whether a user-approved settings change could ever make the gate eligible remain unresolved. No setting was changed and no unlock command was sent. Do not infer that the prior community evidence overrides the live gate. See [Phase 16.2 evidence](AURA_PHASE16_2_BOOTLOADER_RESULTS.md).
