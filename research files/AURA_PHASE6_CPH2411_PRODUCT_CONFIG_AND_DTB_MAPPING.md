# Project AURA Phase 6 — CPH2411 Product Configuration and DTB Mapping

**Review date:** 8 December 2026  
**Target baseline:** OnePlus 10R India CPH2411 / MT6895, OOS14 .640, bootloader locked.  
**Method:** Read-only review of preserved DTBO analysis, saved kernel-source excerpts, and bounded local product/config searches.

## Findings

**No exact CPH2411 product definition or selected base-DTB/DTBO build configuration was found in the inspectable evidence.** The current Windows-visible workspace has no Android/device/vendor source roots. WSL access was denied, so the kernel source could not be freshly searched in Phase 6.

### Product identity evidence

- The retained OOS14 .640 OTA analysis identifies the target as CPH2411 and provides the stock boot, vendor_boot, DTBO, and related reconstructed partition images.
- Firmware and Firmware2 payload_properties.txt files contain CPH2411 target-version strings and oplus_separate_soft=21862. This supports the package/project association only; it is not a product makefile, proof of the installed active overlay, or evidence of the active physical panel.
- The .640 DTBO report records 19 entries. Entries 00, 04, and 08 are project 0x5566 / 21862 candidates. The report identifies Synaptics S3910 touch and BOE NT37701A / Tianma ILI7838A display alternatives in those candidates.
- The active DTBO entry and actual panel/touch combination remain unknown.

### Source and selection evidence

The retained Phase 4 source inspection captured these files from the .500 kernel checkout:

- arch/arm64/boot/dts/mediatek/oplus6895_21861.dts
- arch/arm64/boot/dts/mediatek/oplus6895_21863.dts
- arch/arm64/boot/dts/mediatek/oplus6895_21861_T0.dts

The captured files begin with /plugin/;, so they are overlay fragments. Their names and includes concern 21861/21863 and an EVT charge include; they do not establish a CPH2411/21862 base DTS. The generic MediaTek DTS Makefile excerpt lists reference boards and does not list these Oplus fragments.

The inspected Android.mk derives DTB/DTBO names from product inputs including DTB_IMAGE_NAMES and DTB_OVERLAY_IMAGE_NAMES, or alternate PLATFORM_DTB_NAME and PROJECT_DTB_NAMES. The source inspection did not identify a CPH2411 product file supplying those values. The referenced MediaTek build_dtbimage.mk and build_dtboimage.mk were not found under the searched AURA device/kernel roots. Direct Phase 6 WSL search could not be performed.

## Required mapping status

| Question | Status | Finding |
|---|---|---|
| CPH2411 product-specific base DTS? | **UNKNOWN / not found in inspected scope** | No CPH2411 base DTS or product configuration is recorded. WSL home could not be searched directly in Phase 6. |
| Project 21862 base configuration? | **PARTIALLY VERIFIED** | OTA metadata and DTBO entries identify project 21862, but no build-side base-DTB configuration was found. |
| Exact source overlay for a .640 candidate? | **UNKNOWN** | The saved kernel source excerpts show 21861/21863/T0 plugin files, not a proven match to the .640 21862 candidate entries. |
| Product-selected DTB/DTBO? | **UNKNOWN** | No KERNEL_CONFIG_FILE, DTB_IMAGE_NAMES, DTB_OVERLAY_IMAGE_NAMES, PLATFORM_DTB_NAME, or PROJECT_DTB_NAMES value was found for CPH2411. |
| Active physical panel/touch? | **UNKNOWN** | Candidate alternatives exist; no active-entry or runtime hardware evidence was collected in this read-only phase. |
| Stock packaging selection rules? | **PARTIALLY VERIFIED** | Android.mk template and stock image formats are recorded, but the external MediaTek image makefiles and product values are missing from inspected evidence. |

## Conclusion

Do not select a base DTB or overlay from the candidate list. The current evidence maps project 21862 candidates in the .640 DTBO but does not connect one candidate to the CPH2411 product build or the active hardware configuration. No DTB/DTBO was built, applied, or otherwise altered.

## Evidence

- [Phase 4 CPH2411 DTB/DTBO mapping](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md)
- [OOS14 .640 boot-image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
- [Phase 4 source/build inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 6 bounded local inventory and search log](../logs/AURA_Phase6_LocalProductConfigDiscovery_20261208_2150.txt)
- [Firmware payload properties](../Firmware/payload_properties.txt)
- [Firmware2 payload properties](../Firmware2/payload_properties.txt)
- [Phase 5 dependency map](AURA_PHASE5_BUILD_DEPENDENCY_MAP.md)
