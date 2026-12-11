# CPH2411 Unlock Decision Checklist

**Review date:** 8 December 2026  
**Current outcome:** **Not ready for an unlock decision.** Unlock is likely possible based on community evidence, but current OEM-unlock availability is unconfirmed and a tested full recovery path is missing. This checklist is informational; it does not authorize or instruct an unlock.

## Readiness gates

| Gate | Current status | Evidence needed before a decision |
|---|---|---|
| Exact phone/build recorded | **Pass** | Existing ADB baseline: CPH2411 / OP5566L1, OOS14 `.640`, locked/green, slot `_b` |
| OEM unlocking entry | **Unknown** | Visual check only; note presence/state, do not toggle |
| Bootloader unlock ability | **Unknown** | No Fastboot `get_unlock_ability` or unlock attempt; require exact-model support and a later separately approved diagnostic plan |
| Official OnePlus CPH2411 unlock policy | **Not confirmed** | Written India support confirmation on token/account/wait prerequisites and warranty impact |
| User data backup | **Unknown** | Separate verified backup of anything important; assume unlock wipes all user data |
| Stock OTA provenance and integrity | **Partial / strong internal consistency** | `.640` payload hash, OTA signatures against embedded certificate and all 42 partition hashes verify; external cert pinning not done |
| Complete stock restore workflow | **Fail / unknown** | Need a model-matched, tested method that works if Android/recovery fails; an OTA payload is not a hard-brick restore plan |
| Rollback floors and slot behavior | **Unknown** | Stored AVB rollback floors and safe recovery behavior are not available from the extracted metadata |
| Temporary boot path | **Unknown** | No exact CPH2411 `fastboot boot` evidence; do not assume non-writing boot is supported |
| Custom Android compatibility | **Promising, not validated** | Current maintainer claims CPH2411 `.640`; exact asset names/hashes, firmware bundling and per-model test confirmation still needed |
| Native Linux boot readiness | **Fail** | Kernel source/config/build inputs misaligned/incomplete; board DT and drivers incomplete; no OEM signing path |
| User accepts risks | **Not recorded** | Explicitly understand factory reset, AVB state, OTA/app/DRM/warranty uncertainty and service-repair exposure |

**Decision rule:** keep the bootloader locked until every required gate is resolved or the user explicitly accepts a documented residual risk after reviewing a concrete recovery plan. The current evidence is not enough to call the device recovery-ready for experimentation.

## Safe visual OEM-unlocking check

This check only reads the Settings screen. **Do not toggle OEM unlocking.** No ADB, Fastboot, root, reboot, data clear or device modification is needed.

1. If Developer options is already enabled, open **Settings ? System settings** or **Additional settings ? Developer options**. Menu wording may vary slightly on OOS14.
2. If Developer options is not shown, open **Settings ? About device ? Version**, locate **Build number**, and tap it seven times. Enter the phone's screen-lock PIN if Android asks. This enables the Settings menu only; stop before changing any developer setting.
3. In Developer options, locate **OEM unlocking** or **Allow bootloader unlocking**. Record whether the row is present and whether its switch appears enabled or disabled. Leave it exactly as found and exit Settings.

Interpretation:

- **Present and enabled:** Android's UI currently permits the unlock request to be considered. It does not prove the bootloader will accept it or that unlocking is safe.
- **Present and disabled:** the request is not currently enabled. Do not turn it on during this review; the state may reflect user policy, network/account conditions, carrier/build policy or device behavior.
- **Absent:** this UI does not expose the control in the current state. That is not conclusive proof that CPH2411 hardware can never be unlocked, nor proof that it can.
- **Greyed out or unavailable:** record any explanatory message verbatim. Do not try workarounds.

## What a later decision must explicitly account for

- AOSP's standard unlock transition requires user confirmation and factory-resets data.
- Unlocked boot state weakens the current AVB trust state; banking/Play Integrity, DRM and enterprise controls can be affected.
- OnePlus warranty handling for this exact India model is not settled by public policy.
- OTA behavior while unlocked or after custom images is not guaranteed.
- A/B slot `_a` is not assumed to be a spare recovery slot. Do not relock a modified chain.
- The current `.640` rollback OTA reconstructs all of its 42 target partitions, but no full-device calibration backup or hard-brick restore path has been proven.
- The only current Android custom-ROM candidate is unofficial and requires writes plus a data wipe. It is not native Linux.
- `fastboot boot` is unknown; no image should be tested based on assumption.

## Sources and supporting reports

- [AOSP unlock behavior](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking)
- [OnePlus India warranty policy](https://www.oneplus.in/support/warranty-policy)
- [OnePlus India unlock-token applicability](https://service.oneplus.com/in/search/search-detail?id=op588)
- [Maintainer's CPH2411 `.640` Android ROM requirements](https://github.com/Oneplus-10R/releases)
- [`AURA_BOOTLOADER_UNLOCK_READINESS.md`](AURA_BOOTLOADER_UNLOCK_READINESS.md), [`AURA_FASTBOOT_TEMP_BOOT_CAPABILITY.md`](AURA_FASTBOOT_TEMP_BOOT_CAPABILITY.md), [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md), [`AURA_CPH2411_CUSTOM_ROM_COMPATIBILITY.md`](AURA_CPH2411_CUSTOM_ROM_COMPATIBILITY.md).
