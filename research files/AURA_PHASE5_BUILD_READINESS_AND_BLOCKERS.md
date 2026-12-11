# Project AURA Phase 5 — Build Readiness and Blockers

**Review date:** 8 December 2026  
**Decision target:** Whether the preserved OnePlus 10R kernel source is ready for a reproducible, bounded kernel build.  
**Current device state:** CPH2411 / OOS14 .640, bootloader locked, Verified Boot green. No device operation was performed.

## Readiness decision

**Not ready for a build.** The recorded source is a clean .500 kernel snapshot, while the target is .640. The inspected Android/MediaTek integration is a template, not a self-contained recipe. Exact product configuration, build scripts, toolchain, product tree, and CPH2411 DTB/DTBO selection have not been established.

No build, package, install, download, source modification, or phone command was performed. The incomplete vendor-module checkout remains untouched with its recorded 9,812 status entries.

## Blockers by priority

| Priority | Blocker | Evidence | Closure condition |
|---|---|---|---|
| P0 — source provenance | Kernel commit 6cb69107b8155aa2de3bbfc262a73d4fef61a5d4 names CPH2411 .500. No .640 source commit or verified .500-to-.640 diff is recorded. The .640 kernel string is 5.10.198-android12-9-o-gde711a41f199; a matching string alone does not establish source identity. | Phase 4 inventory, Phase 3 source assessment, Phase 5 evidence log. | Establish authoritative source-to-.640 provenance or explicitly bound the target before proposing a compile. Do not pull or switch source in this step. |
| P1 — scripts and integration context | Android.mk expects generated product config and calls build/build.sh or build/build_abi.sh; neither was present in the inspected checkout. Required Android/MediaTek makefiles were not found in the searched AURA roots. | Captured Android.mk excerpts in Phase 4 source inspection log. | Locate pre-existing dependencies and revisions or document that the standalone path is unavailable. |
| P1 — defconfig and product variables | No root .config, named MT6895 defconfig, or matching filename result was found. KERNEL_DEFCONFIG, overlays, KERNEL_CONFIG_FILE, DTB_IMAGE_NAMES, and DTB_OVERLAY_IMAGE_NAMES are unresolved. | Phase 4 inventory and Android.mk lines 14–21, 110–115, 127–130. | Identify the actual CPH2411 product target and exact config values in existing local source; do not guess a defconfig. |
| P1 — compiler | Active config declares LLVM and LLVM integrated assembler; captured PATH lacks Clang and LLD. GCC 14.2 does not satisfy the declared LLVM setup. The GCC variant config is empty. | Phase 4 source inspection log and Phase 3 host inventory. | Identify an already-installed compatible toolchain and version, or make a separate decision about obtaining one. Do not install or download compilers during this research. |
| P1 — DTB/DTBO mapping | Available Oplus 21861/21863/T0 DTS files are overlays, not a proven CPH2411 base tree. The .640 DTBO has multiple 21862 candidates and the active one is unknown. Packaging makefiles were not located in the checked AURA roots. | Phase 4 source excerpts and .640 DTBO mapping report. | Identify exact base DTB, 21862 source overlay, product selection, and packaging rules. |
| P2 — modules and ABI | Preserved vendor-module checkout has 9,812 status entries and must not be repaired. Stock .640 modules identify dependencies but do not prove compatibility with a future build. | Phase 3 inventory and existing boot-feasibility records. | Use read-only module metadata and a provenance-matched source/config; do not use the incomplete checkout as build input. |
| P2 — host capacity | Inventory showed 7.4 GiB WSL-visible RAM and 951 GiB virtual free, but about 136.5 GiB physical C: free at that capture. | User-run Phase 3 inventory. | Remeasure host resources and physical free space before any future approved build. |

## Earliest achievable milestone

The next safe milestone is a **read-only build-input provenance map** using files already present:

- enumerate existing Android/MediaTek product roots and required makefiles;
- identify the product configuration supplying kernel defconfig and DTB/DTBO variables;
- inventory compiler and build-script paths without installing or downloading;
- match the product base DTB and 21862 overlay to the .640 reference;
- record source revisions and hashes without changing either checkout.

This can establish whether a reproducible kernel-only recipe can be assembled. It does not compile a kernel or create a boot image.

## Build and boot are separate decisions

A successful compile would not demonstrate that the result can be packaged or booted. Stock .640 uses Android boot v4, vendor_boot v4 with an MT6895 DTB table, a separate 19-entry DTBO, and AVB metadata. Custom packaging arguments and bootloader acceptance are not established. The phone remains locked; no OEM signing route for a user-built Linux kernel/initramfs has been found. Unlocking, wiping, flashing, temporary boot, recovery operations, and partition changes require a separate user decision after recovery readiness is reviewed.

## Recommendation

Keep the locked .640 baseline and both source checkouts unchanged. Do not build yet. Complete the read-only provenance map first. Then prepare a bounded proposal with exact source revision, config, toolchain, command, output directory, expected artifacts, and write scope for review before any build is run.

## Evidence references

- [Exact kernel build-recipe assessment](AURA_PHASE5_EXACT_KERNEL_BUILD_RECIPE.md)
- [Dependency map](AURA_PHASE5_BUILD_DEPENDENCY_MAP.md)
- [Phase 4 source inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 5 read-only evidence log](../logs/AURA_Phase5_ReadOnlyEvidence_20261208_204417.txt)
- [Phase 3 kernel source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Phase 3 build-input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [Phase 4 DTB/DTBO mapping](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md)
- [OOS14 .640 boot-image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
