# CPH2411 Bootloader and Custom Boot Research

**Checked:** 8 December 2026  
**Device baseline:** OnePlus 10R CPH2411 / OP5566L1, Indian OxygenOS 14.0.0.640(EX01), Android 14, locked bootloader, AVB green, slot `_b`  
**Scope:** Research and read-only inspection only. No fastboot mode entry, unlock, root, flash, wipe, slot change, image boot or partition write was performed.

## Executive finding

The strongest available evidence indicates that an Indian OnePlus 10R CPH2411 is *probably* unlockable through the ordinary Android OEM-unlock setting and the bootloader Fastboot command `fastboot flashing unlock`. Exact-device community guides and custom Android development exist for the 10R/Ace family. However, OnePlus does not publish a CPH2411-specific unlock procedure in the official unlock-token article, and the phone's current Android properties do not prove that OEM unlocking is available or enabled on this `.640` installation. Treat unlockability as **strongly indicated by community evidence, not confirmed by OnePlus for this exact build**.

Unlocking is not an authorized or safe shortcut to Linux today. AOSP specifies that unlocking triggers a factory reset and changes the verified-boot state. The exact `.640` boot artifact set is still split across extraction folders, the device kernel checkout is `.500`, and the exact CPH2411 Linux boot contract is unresolved. No OnePlus program was found that will sign a user-built Linux kernel/initramfs for the stock locked trust chain. Keep the current bootloader locked while those gaps remain.

## 1. Model and regional variant

OnePlus Community's device-specific update and rollback posts list **CPH2411 and CPH2423 as separate India OnePlus 10R models**, and OnePlus published a separate OOS 14.0.0.640(EX01) package for each. OnePlus's specification page lists 80 W / 5,000 mAh and 150 W / 4,500 mAh configurations; its India launch page calls the 150 W configuration the Endurance Edition. Community model maps and firmware listings associate CPH2411 with the 150 W India configuration and CPH2423 with the 80 W India configuration; the Chinese OnePlus Ace is PGKM10. Do not treat CPH2411, CPH2423 and PGKM10 images as interchangeable merely because community ROMs use the shared `pickle` name. Confirm the exact target model and the maintainer's supported variant/build before any future image decision.

The live phone identifies as CPH2411 / OP5566L1 and is running the corresponding India OOS 14 `.640` build. See the existing [read-only baseline log](logs/OOS14_ADB_Baseline_20261208_134617.txt) and [hardware inventory](logs/OOS14_ReadOnly_Hardware_Inventory_20261208_135132.txt).

Sources: [OnePlus 10R specifications](https://www.oneplus.in/10r/specs); [OnePlus Community OOS 14.0.0.640 package list](https://community.oneplus.com/thread/1733980920295194629); [model code map](https://github.com/KHwang9883/MobileModels/blob/master/brands/oneplus_en.md).

## 2. Official bootloader-unlock route

### What the evidence says

| Question | Finding | Evidence quality |
|---|---|---|
| Is CPH2411 OEM unlocking supported? | **Likely yes, but not confirmed by an official CPH2411 unlock page or this live build.** A 4PDA user report describes unlocking a CPH2411, and unofficial 10R/Ace Android development exists. | Medium: exact-model user report and maintainer work; not OEM confirmation |
| Expected unlock command | `fastboot flashing unlock` is the best-supported command for CPH2411. It matches AOSP and appears in exact-model community material. One third-party how-to lists CPH2411 but misstates its charging configuration, so use it only as corroboration for the command name, not as a reliable procedure. | Medium/low: user report + third-party command reference + AOSP; no CPH2411-specific OnePlus guide |
| OEM unlock toggle | AOSP's standard flow requires Developer options > OEM unlocking to allow flashing unlock. Exact-device guides name the same setting. Whether the toggle is present/enabled on this `.640` phone was not verified in Settings. | Medium |
| OEM token/account binding/wait | No CPH2411 India token, account-binding, SIM-unlock or waiting-period requirement was found. OnePlus's token article describes a carrier-specific process and does **not** list the 10R. That article's T-Mobile SIM-unlock/token steps must not be applied to this Indian retail model. | Moderate negative finding; no official CPH2411 process found |
| Data wipe | A factory reset is expected and specified by AOSP for a successful unlock transition. Plan for complete loss of user data. | High: AOSP platform requirement |

### Live property check

The latest read-only ADB check still reports `ro.boot.flash.locked=1`, `ro.boot.vbmeta.device_state=locked`, and `ro.boot.verifiedbootstate=green`. `ro.oem_unlock_supported` was blank; `settings get global oem_unlock_allowed` returned `null`; `sys.oem_unlock_allowed` returned `0`. AOSP documents `ro.oem_unlock_supported` as a capability property and `get_unlock_ability` as the bootloader gate. The blank/zero/null observations mean **this capture does not confirm current unlock availability**; they do not outweigh or conclusively refute the community evidence. We did not enter the bootloader to query `get_unlock_ability`, and did not toggle any setting. The serial-free output is preserved in [`logs/OOS14_Bootloader_ReadOnly_20261208.txt`](logs/OOS14_Bootloader_ReadOnly_20261208.txt).

### Expected prerequisites, if separately authorized in the future

The likely CPH2411 flow requires Developer options with OEM unlocking available and enabled, the actual bootloader Fastboot mode (not just Android userspace `fastbootd`), compatible platform-tools/USB driver, and physical confirmation on the phone. AOSP specifies `fastboot flashing unlock`; the device should show a warning and wipe user data before setting the unlocked state. A 4PDA user report and a third-party exact-model guide name that command; the guide contains a variant-spec error, so the user report and AOSP carry more weight. A OnePlus account, unlock token, carrier SIM unlock, or waiting period is not evidenced for the India CPH2411.

**Do not run this command during the current research:** `fastboot flashing unlock`. It is destructive by design and would change the phone's state and erase data.

### Warranty, OTA, AVB and security

- **Warranty:** OnePlus India's public warranty policy excludes software-related issues and damage from improper or unapproved operation/service, but does not clearly state that unlocking alone automatically voids every CPH2411 hardware warranty claim. OnePlus's unlock-token article warns that unsigned custom ROMs can break functions, affect data and cause damage, but its token workflow is for the models it lists, not CPH2411. Exact warranty handling for an unlocked India CPH2411 is therefore **not settled by the sources reviewed**; only OnePlus India support can give a case-specific answer.
- **OTA:** No CPH2411-specific OnePlus guarantee was found for official OTA installation while unlocked or after changing boot images. An untouched stock system may behave differently from a modified boot/vendor_boot/vbmeta set. An OTA can replace a custom kernel or make it incompatible. Community ROM OTA support is maintained by that ROM project, not OnePlus.
- **AVB:** An unlocked Android bootloader normally reports the unverified/orange state and permits images outside the OEM root of trust. This removes the assurance provided by the current locked/green chain and may affect Play Integrity, enterprise policy, DRM and banking apps. It is not equivalent to disabling every check in every partition.
- **Rollback:** AVB rollback protection can keep per-partition version floors in tamper-evident storage. Unlocking does not prove those floors are reset or that older bootloader/vendor images will be accepted. The CPH2411 rollback indexes for this phone have not been extracted. Do not infer that the active `_b` slot makes `_a` a safe test slot.
- **SIM/carrier:** CPH2411 is the India retail model in OnePlus's India model listings; the token/SIM-unlock steps on OnePlus's page are explicitly framed around supported carrier editions, including T-Mobile. No carrier unlock prerequisite was found for the India retail model.

Sources: [AOSP lock/unlock behavior](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking); [AOSP verified-boot device states](https://source.android.com/docs/security/features/verifiedboot/device-state?authuser=0); [AOSP AVB and rollback protection](https://source.android.com/docs/security/features/verifiedboot/verified-boot); [OnePlus unlock-token article and its applicable model list](https://service.oneplus.com/in/search/search-detail?id=op588); [OnePlus India warranty policy](https://www.oneplus.in/support/warranty-policy).

## 3. Device-specific custom Android and boot-path evidence

### Projects found

- An XDA thread titled **“[Shared] LineageOS (Unofficial) 10R/Ace”** exists for the shared 10R/Ace `pickle` family. It is unofficial, not LineageOS's official device support. The XDA page was not readable through the research browser, so the precise current first-post instructions and exact tested model list could not be independently checked here.
- A maintainer-hosted SourceForge project lists an unofficial LineageOS 21 `pickle` build, and separate `boot.img`, `vendor_boot.img`, and `dtbo.img` files. The same project lists an unofficial crDroid 14 build with boot/vendor_boot/DTBO companion images. These filenames show device-specific Android image packaging work, not a supported native Linux image or proof that every model/firmware combination works.
- ROM indexes list additional unofficial Android builds, including newer LineageOS/PixelOS/crDroid-family releases. Those indexes are discovery aids only; they do not substitute for the maintainer's exact device/firmware instructions. No official LineageOS support page for CPH2411 was identified.
- A OnePlus 10R community forum has stock firmware, kernel/root and custom ROM discussion for CPH2411/CPH2423/PGKM10. Some recovery/unbrick advice is user-contributed and should not be treated as a validated recovery procedure.

### What this proves—and what it does not

The `pickle` Android builds strongly indicate that at least some OnePlus 10R/Ace-family configurations can run non-OEM-signed Android after an unlock path and with matching boot, vendor_boot and DTBO artifacts. This is useful evidence that the vendor boot chain can be used for custom **Android** development.

It does **not** prove that an arbitrary kernel/initramfs will boot; that `fastboot boot` (temporary RAM boot) is implemented or safe on this bootloader; that a recovery image can be temporarily booted; that CPH2411, CPH2423 and PGKM10 all share compatible images; or that Linux has the necessary board drivers, firmware, power, display and modem support. AOSP's `fastbootd` is a userspace mode reached through recovery and is distinct from bootloader Fastboot; it is not evidence of a one-shot kernel boot path.

### Supported/unsupported path assessment

| Path | Assessment for CPH2411 | Reason |
|---|---|---|
| Official stock OOS boot and recovery | Supported while the phone remains on its stock, verified software | Current live phone is stock and green; official India support offers service and model-matched software packages |
| Standard unlock then matching community Android | **Community-demonstrated / likely**, not OnePlus-supported | Unofficial `pickle` ROM and image packages exist; exact firmware and sub-variant requirements must come from the maintainer |
| `fastboot flashing unlock` | **Likely supported**, exact current `.640` bootloader state not confirmed | AOSP plus exact-model community guides; no direct Fastboot query was performed |
| `fastboot boot <image>` temporary boot | **Unknown; not established for CPH2411** | No exact-device authoritative source confirming the command/result was found. Do not assume generic Fastboot clients imply device bootloader support |
| Temporary custom recovery boot | **Unknown** | No exact CPH2411 maintainer procedure or verified recovery image/command was confirmed |
| Locked-bootloader unsigned custom image | **Unsupported in the current evidence** | Current chain is locked/green; no OEM key/signing path for AURA exists |
| Native Linux on CPH2411 | **Not currently supported / not boot-ready** | No CPH2411 mainline/mobile Linux port; kernel and hardware gaps remain in [AURA boot feasibility](AURA_BOOT_FEASIBILITY.md) |

Sources: [XDA shared unofficial 10R/Ace LineageOS thread](https://xdaforums.com/t/shared-lineageos-unofficial-10r-ace.4718351/); [maintainer SourceForge LineageOS files](https://sourceforge.net/projects/oneplus-10r/files/LineageOs/); [maintainer SourceForge crDroid files](https://sourceforge.net/projects/oneplus-10r/files/Crdroid/); [OnePlus 10R/Ace community development thread](https://xdaforums.com/t/any-developer-working-on-a-custom-rom-for-10r.4466675/); [AOSP fastbootd](https://source.android.com/docs/core/architecture/bootloader/fastbootd?authuser=302792331).

## 4. OEM-signed boot route

OnePlus provides signed OxygenOS firmware and beta/rollback packages for the 10R. Those are OEM-built Android releases. No public OnePlus developer program, beta channel, signing portal, user certificate enrollment or OEM-authorized process was found that accepts a user-built CPH2411 Linux kernel/initramfs or adds the user's key to the device root of trust.

AOSP describes user-settable roots of trust as a device feature, but no evidence shows CPH2411 implements a user-enrollable signing key. The community Android ROMs rely on an unlocked bootloader; that does not demonstrate an OEM signature. With the current bootloader locked, **an OEM-signed AURA image route is not known and should be treated as unavailable**.

## 5. Future custom boot plan, only after a separate decision

This section is planning context, not an instruction to act now.

### Required evidence and artifacts before any device boot

1. Confirm the exact handset variant, current build, bootloader capability and maintainer's CPH2411 support for the chosen software. The present ADB record does not confirm the OEM unlock toggle or `fastboot boot` support.
2. Preserve a verified, off-device backup and a complete, provenance-checked official CPH2411 OOS14 `.640` restore set. The current `C:\AURA\Recovery\payload.bin` is the 6.48 GB rollback OTA. Extracted artifacts in the workspace are split across `Recovery/OOS14` and `Recovery/OOS14_GO`; do not mix them until hashes, source payload and AVB metadata are reconciled.
3. Parse the exact `boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vbmeta_system`, `vbmeta_vendor`, and related firmware images with Android image/AVB tools. Current local evidence sees A/B boot/vendor_boot/dtbo/vbmeta partitions, Android v4 boot/vendor_boot headers and a 19-entry DTBO. A dedicated `recovery` or `init_boot` partition was not listed in the prior live name capture; verify the final map instead of assuming either exists.
4. Obtain a build set matching the chosen CPH2411 Android/vendor baseline. Current device kernel source is an OOS14 `.500` snapshot, not `.640`; standalone build inputs are incomplete. Do not repair the existing incomplete vendor checkout.
5. Prepare the native Linux-specific boot contract: a CPH2411 kernel/config, selected board DTB and DTBO, appropriate v4 boot/vendor_boot ramdisk layout, kernel command line/bootconfig, initramfs, modules and exact firmware dependencies. Retain the matching vendor/firmware and stock AVB artifacts. Do not substitute 10R-family Android ROM images for a Linux image.
6. Determine whether the exact bootloader supports a no-write temporary boot of the validated Linux image. This remains unknown. If it does not, any alternative would write a boot partition and needs a distinct explicit decision, exact partition/image map, and a tested stock restore plan. No slot is presumed spare.

### Risks

| Failure | Risk and realistic limit |
|---|---|
| Unlock transition | Full factory reset/data loss is expected. Work-profile, DRM, Play Integrity and app trust may be affected. |
| Wrong boot/vendor_boot/DTBO or kernel mismatch | Bootloop, no display/input, failure to mount data, thermal/charging faults or inability to return to Android without recovery. |
| AVB/vbmeta mismatch | Boot refusal, verification errors or a device requiring matching stock images. Do not use generic vbmeta-disable recipes. |
| Wrong slot or rollback version | A/B does not guarantee a spare bootable slot. AVB rollback indices can reject older boot components. Current `_b` is not a recovery guarantee. |
| Modem/radio loss | A boot-only experiment should not intentionally touch modem partitions, but wrong firmware/partition work can break modem, RF calibration or telephony. Linux modem/IMS support is independently unresolved. |
| Hard brick | Damage to early boot chain/critical MediaTek partitions can prevent Android, recovery and Fastboot. A MediaTek handset does not use Qualcomm MSM/EDL unbrick procedures. No public end-user CPH2411 BROM/download-agent recovery was validated. |
| Recovery unavailable | The official rollback OTA may restore software only while Android/recovery remains able to accept it. It is not proof of a repair path after bootloader/preloader damage. |

Do not relock while running a custom or modified boot chain. Relocking restores strict verification against the OEM trust root and can make non-OEM images unbootable; a failed relock/image pairing can brick the handset.

## 6. Recovery feasibility and current OOS14 baseline

### Practical recovery tiers

1. **Android still boots:** OnePlus publishes model-specific OTA/rollback packages. Its India 10R beta rollback guidance says the local OTA rollback erases all content. The workspace holds the official CPH2411 OOS14 `.640` rollback package and the phone currently boots it. This is the strongest practical user-controlled recovery route while Android is working; it is not a guarantee for a modified boot chain.
2. **Recovery/Fastboot still works:** A matching official image set may allow service or advanced recovery. The present workspace does not yet have a parser-verified, complete set of `.640` fastboot-ready images, and the official OTA is not evidence of a complete one-click fastboot restore procedure.
3. **Early boot chain/MediaTek BROM is damaged:** Use OnePlus India service support/authorized service. MediaTek secure download agents and service authorization are not a proven public recovery path for this exact model. Service cost, warranty coverage and whether board-level repair would be needed cannot be guaranteed.

Qualcomm MSM Download Tool/9008 instructions found in generic OnePlus tutorials are not applicable to the MT6895 CPH2411. Unofficial 4PDA/repair-shop scripts and paid flashing tools were not accepted as a safe recovery plan.

### Does OOS14 help?

- **Advantage:** OOS14 `.640` is the established, live, locked/green baseline; a matching official rollback OTA is preserved. This gives a stable reference and known stock recovery package while research continues.
- **Limit:** It does not make bootloader unlocking safer or enable OEM signing. The local kernel source checkout is `.500`, and extracted boot/vendor_boot/DTBO/vbmeta images are split/incompletely parsed. Some community ROM releases are older and may expect a different OOS/vendor/firmware level.
- **No downgrade requirement found:** No evidence indicates CPH2411 must leave OOS14 to unlock. Keep this OOS14 baseline and do not downgrade for unlock research.

Official references: [OnePlus India rollback/support thread listing CPH2411 and CPH2423](https://community.oneplus.com/thread/1496526107371896835); [OOS14 `.640` rollback package listing](https://community.oneplus.com/thread/1733980920295194629); [OnePlus India support/service](https://service.oneplus.com/in).

## 7. Confirmed facts, inference and unknowns

### Confirmed

- The phone currently reports CPH2411 / OP5566L1, OOS14 `.640`, locked bootloader, AVB locked/green and active slot `_b`.
- Current read-only ADB did not expose `ro.oem_unlock_supported`; `sys.oem_unlock_allowed=0`; no fastboot capability query was performed.
- OnePlus publishes distinct India OOS `.640` packages for CPH2411 and CPH2423.
- Unofficial `pickle` Android ROM releases and boot/vendor_boot/DTBO image files exist; the XDA Lineage thread is explicitly unofficial and shared with the 10R/Ace family.
- OnePlus's official token article does not list CPH2411 among the models for its token flow.
- AOSP says `fastboot flashing unlock` requires unlock ability and physical confirmation, and the unlock transition resets user data.
- The exact `.640` boot/AVB image set and restore route from a hard brick are not yet verified.

### Inference, with confidence

- **Likely (medium confidence):** India CPH2411 supports the standard OEM-unlock + `fastboot flashing unlock` route, based on exact-model community instructions and custom Android development.
- **Likely (medium confidence):** No OnePlus account, token, SIM carrier unlock or waiting period is required for ordinary India CPH2411 units; these are not in the model-specific route found and the official token flow is for separately listed carrier models.
- **High confidence:** If custom Android boots, it does not prove mainline/native Linux support; Android ROMs retain Android vendor integration, HALs and proprietary firmware.
- **High confidence:** A locked/green bootloader will not accept an arbitrary unsigned AURA image absent an OEM-approved key/path.

### Unknown / still needs exact evidence

- Whether OEM unlocking is currently offered/enabled in the phone's Developer options on this `.640` installation.
- Bootloader `get_unlock_ability` and accepted command response for this exact handset/build. We did not enter Fastboot.
- Whether bootloader Fastboot implements `fastboot boot`, and whether it will accept a CPH2411 image of the required size/header without writing partitions.
- The exact CPH2411 vs CPH2423 vs PGKM10 support matrix, Android base/firmware prerequisites and current install steps for each active ROM maintainer release.
- The complete `.640` AVB descriptor chain, rollback indices, full image hashes/provenance and known fastboot/service recovery workflow.
- OnePlus's case-specific warranty handling for an India CPH2411 bootloader unlock and the support/price for a service-center recovery after a failed custom boot.
- Any hidden or non-public OEM Linux signing route; none was found publicly.

## 8. Recommendation and safe next action

Keep the CPH2411 on OOS14 `.640` with the bootloader locked. The most likely eventual custom-boot route is standard bootloader unlock followed by a device-specific image path, but unlocking wipes data and no one-shot `fastboot boot` path is confirmed. Do not base a Linux plan on the existence of custom Android ROMs, and do not use CPH2423 or PGKM10 images without exact maintainer confirmation.

The safe next action is offline: reconcile and parser-verify the `.640` OTA's `boot`, `vendor_boot`, DTBO and vbmeta set, then review the maintainer's current CPH2411 installation notes and required stock firmware level. If unlockability needs additional confirmation later, visually inspect whether **OEM unlocking** is offered in Developer options without enabling it, and obtain written OnePlus India warranty guidance. No unlock command, Fastboot reboot, image test or partition operation is needed for that review.

## Sources

### Official and platform documentation

- [OnePlus 10R India specifications](https://www.oneplus.in/10r/specs)
- [OnePlus India launch announcement describing the 150 W Endurance Edition](https://www.oneplus.in/press/press-release/stay-in-charge-the-oneplus-10r-5g-launches-in-india)
- [OnePlus Community: CPH2411 / CPH2423 OOS14 rollback packages](https://community.oneplus.com/thread/1733980920295194629)
- [OnePlus Community: CPH2411 India rollback procedure and wipe notice](https://community.oneplus.com/thread/1496526107371896835)
- [OnePlus India bootloader unlock-token article and model applicability](https://service.oneplus.com/in/search/search-detail?id=op588)
- [OnePlus India warranty policy](https://www.oneplus.in/support/warranty-policy)
- [OnePlus India service support](https://service.oneplus.com/in)
- [AOSP: lock and unlock the bootloader](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking)
- [AOSP: verified-boot device state](https://source.android.com/docs/security/features/verifiedboot/device-state?authuser=0)
- [AOSP: Verified Boot and rollback protection](https://source.android.com/docs/security/features/verifiedboot/verified-boot)
- [AOSP: fastbootd and userspace Fastboot](https://source.android.com/docs/core/architecture/bootloader/fastbootd?authuser=302792331)

### Exact-device development sources

- [XDA: Shared unofficial LineageOS for OnePlus 10R/Ace](https://xdaforums.com/t/shared-lineageos-unofficial-10r-ace.4718351/)
- [SourceForge maintainer project: unofficial `pickle` LineageOS files](https://sourceforge.net/projects/oneplus-10r/files/LineageOs/)
- [SourceForge maintainer project: unofficial `pickle` crDroid files](https://sourceforge.net/projects/oneplus-10r/files/Crdroid/)
- [XDA: OnePlus 10R custom ROM development discussion](https://xdaforums.com/t/any-developer-working-on-a-custom-rom-for-10r.4466675/)
- [4PDA OnePlus 10R/Ace firmware thread, including a user-reported CPH2411 unlock](https://4pda.to/forum/index.php?showtopic=1050017&st=1420) (community report; not official support)
- [Third-party CPH2411 unlock how-to](https://androidbiits.com/unlock-bootloader-oneplus-10r-cph2411-easily/) (low-confidence corroboration only; its variant specifications conflict with OnePlus's published specs)
- [OnePlus model-code map (community maintained)](https://github.com/KHwang9883/MobileModels/blob/master/brands/oneplus_en.md)

### Existing local evidence

- [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md)
- [`AURA_RECOVERY_AND_RISK.md`](AURA_RECOVERY_AND_RISK.md)
- [`Recovery/device-properties.txt`](Recovery/device-properties.txt)
- [`Recovery/rollback-properties.txt`](Recovery/rollback-properties.txt)
- [`logs/OOS14_ADB_Baseline_20261208_134617.txt`](logs/OOS14_ADB_Baseline_20261208_134617.txt)
- [`logs/OOS14_Supplemental_ReadOnly_20261208_140959.txt`](logs/OOS14_Supplemental_ReadOnly_20261208_140959.txt)
- [`logs/OOS14_Bootloader_ReadOnly_20261208.txt`](logs/OOS14_Bootloader_ReadOnly_20261208.txt)
