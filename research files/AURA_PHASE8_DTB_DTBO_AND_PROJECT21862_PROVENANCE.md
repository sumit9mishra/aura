# Project AURA Phase 8 - DTB, DTBO and Project 21862 Provenance

**Target:** OnePlus 10R CPH2411 / OP5566L1, OOS14 `.640`, MT6895  
**Evidence basis:** Existing offline OTA/image analysis and retained source/build inspection; no image was changed or applied.

## Confirmed stock-image facts

The Phase 2 image verification record identifies:

- `vendor_boot.img`: Android vendor boot header v4, one vendor ramdisk table entry, one DTB table entry; DTB area 308,024 bytes. FDT root `compatible=mediatek,MT6895`, model `MT6895`.
- `dtbo.img`: 3,006,464 bytes, SHA-256 `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22`; version 0 table with 19 entries.
- The OTA also includes boot v4 and an AVB chain; the exact image hashes and AVB caveats are preserved in `logs/OOS14_Phase2_BootImage_Verification_20261208.txt`.

The generic MT6895 root confirms SoC-family compatibility only. It does not name a CPH2411 board DTS or prove which base board Linux must use.

## Project 21862 evidence

The saved ADB/firmware analysis records `ro.separate.soft=21862` and OTA firmware metadata property `oplus_separate_soft=21862`. The saved `ro.boot.project_id` value was blank. The OTA DTBO parser found candidates 00, 04, and 08 whose `platform_support_project` / match lists include `0x5566` (decimal 21862), alongside other project IDs.

| DTBO entry | Recorded `custom0` metadata | Relevant overlay strings | External fixup symbols found in base DTB |
|---|---:|---|---:|
| 00 | `0x5565` | Synaptics S3910 touch; BOE NT37701A and Tianma ILI7838A panel alternatives | 79/79 |
| 04 | `0x0000` | Synaptics S3910 touch; BOE NT37701A and Tianma ILI7838A panel alternatives | 70/70 |
| 08 | `0x5567` | Synaptics S3910 touch; BOE NT37701A and Tianma ILI7838A panel alternatives | 79/79 |

The parser establishes structural candidate relevance and symbol-name correspondence. It does not establish the bootloader's `custom0` selection rule, an active candidate, or the physically installed display/touch combination. The multiple `custom0` values must not be interpreted as the selected index without verified selection semantics.

## Product/source reconciliation

The local OOS14 kernel tree has generic MT6895/Oplus DTS material and integration scaffolding. Existing Phase 6/7 searches found no CPH2411 product makefile, CPH2411 base DTS, project-21862 selected base DTB, defconfig selection, `DTB_IMAGE_NAMES`, `DTB_OVERLAY_IMAGE_NAMES`, `PLATFORM_DTB_NAME`, or `PROJECT_DTB_NAMES` values. The available Oplus DTS project-support lists are not product selections. The CPH2411 `.640` candidate source DTS files were not matched to these exact OTA entries.

Public exact-string searches did not locate a CPH2411 `.640` device/product source tree, base DTS mapping, or DTBO packaging manifest. The [OnePlusOSS MT6895 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) is platform-relevant but does not by itself provide the missing product selection. The [Oneplus-10R maintainer repository](https://github.com/Oneplus-10R/releases) documents Android ROM requirements for `.640`; it does not identify the stock active DTBO or prove a native Linux board configuration.

## Field status

| Question | Status | Result |
|---|---|---|
| Does the `.640` package contain an MT6895 DTB? | **VERIFIED** | One generic MT6895 DTB table entry is present in vendor_boot. |
| Is the exact CPH2411 base DTS or named DTB known? | **UNKNOWN / not found** | Generic root identifiers do not identify the product board. |
| Is project code 21862 present in firmware evidence? | **VERIFIED** | OTA metadata and saved device software property identify 21862. |
| Are project-21862-compatible DTBO candidates identified? | **VERIFIED** | Entries 00, 04, and 08 list project `0x5566` among supported projects. |
| Is the active `.640` DTBO entry proven? | **UNKNOWN** | No validated bootloader selection rule or live entry report exists. |
| Is the panel/touch pairing known? | **UNKNOWN** | Candidate overlays contain S3910 and both BOE/Tianma panel alternatives; actual hardware and active pairing remain unresolved. |
| Can the stock `.640` DTB/DTBO be reconciled with source configuration? | **NO, not yet** | Product variables, exact candidate DTS, and packaging metadata are absent. |

## Safe conclusion

Do not choose DTBO 00, 04, or 08 based on `custom0`, project support, or entry order. Do not use these Android overlays as a ready-made native Linux device tree. The next valid mapping requires a verified `.640` source/configuration manifest plus evidence for the board and display/touch variant. No candidate was selected, built, applied, or written to a device in this phase.

