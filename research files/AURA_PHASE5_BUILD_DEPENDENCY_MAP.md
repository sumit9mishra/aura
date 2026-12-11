# Project AURA Phase 5 — Kernel Build Dependency Map

**Review date:** 8 December 2026  
**Target:** OnePlus 10R CPH2411 / MT6895, current OOS14 .640; bootloader locked.  
**Scope:** Read-only map of the preserved kernel source and recorded host inventory. This is not a build instruction.

## Evidence labels

- **Confirmed:** directly present in captured source, inspection logs, or prior verified project evidence.
- **Inferred:** follows from inspected Android/MediaTek build integration, but the exact target is not demonstrated.
- **Unknown:** required file, value, version, or device behavior has not been established.
- **Absent in checked scope:** not found in the named AURA paths; this does not prove absence elsewhere on the machine.

## Dependency chain

Target identity and stock artifacts → source revision aligned to the target → product kernel configuration → Android/MediaTek product context → build scripts and compiler → kernel/module outputs → CPH2411 base DTB and project-21862 DTBO selection → Android boot image packaging contract → separately reviewed AVB, bootloader, and recovery decision.

The chain currently stops before a reproducible compile: the recorded kernel source identifies .500, while target configuration, product context, compiler, scripts, and CPH2411 board selection remain unresolved.

## Inputs and status

| Dependency | Evidence and status | Why it matters / next evidence needed |
|---|---|---|
| Target and stock artifacts | **Confirmed:** CPH2411 India, OOS14 .640. The retained OTA analysis identifies Android boot v4, vendor_boot v4 with one MT6895 DTB table entry, and a 19-entry DTBO. | Defines the compatibility target. Keep the .640 OTA analysis as reference evidence. |
| Kernel source revision | **Confirmed:** /home/sumit/AURA/kernel/oneplus-10r-u14; branch oneplus/mt6895_u_14.0.0_10r; commit 6cb69107b8155aa2de3bbfc262a73d4fef61a5d4. Subject names CPH2411 OOS14 .500. Phase 4 inventory records zero Git status entries. | Clean .500 snapshot is not proven to be source for .640. Establish source provenance or documented delta before treating it as target source. |
| Vendor-module checkout | **Confirmed and protected:** commit 13ad47ca8d7340a4f41abe8a62c962c33f62739d, 9,812 recorded status entries. | Incomplete and expressly preserved. Do not reset, repair, clean, or build it. Stock .640 OTA module metadata is evidence of runtime dependencies, not a replacement source tree. |
| Product defconfig and overlays | **Unknown:** inspection found no root .config, named MT6895 defconfig, or filename matches for *6895*, *oplus*, *pickle*, *mtk*, or *mediatek*. build.config.mtk.aarch64 has only a commented generic DEFCONFIG=defconfig. | Android.mk expects product-supplied KERNEL_DEFCONFIG, KERNEL_DEFCONFIG_OVERLAYS, and build-config inputs. Need the exact CPH2411 product target and config fragments from already-existing source. |
| Android build orchestration | **Confirmed:** Android.mk includes kenv.mk. Lines 14–21 generate a config using product variables, scripts/gen_build_config.py, kernel/configs/ext_modules.list, and overlays. Lines 27–29 call build/build.sh; lines 55–70 select build.sh or build_abi.sh. | This is Android integration, not a standalone command. Both named build scripts were absent from the inspected checkout; no generated build config was captured. |
| Android/MediaTek product tree | **Unknown / absent in checked scope:** Android.mk includes device/mediatek/build/core/build_dtbimage.mk and build_dtboimage.mk. The Phase 4 source search did not find these under searched /home/sumit/AURA/device or kernel roots. kenv.mk availability and content were not captured. | These files and product variables may live in a larger Android tree. Search only existing local directories; do not fetch or initialize a tree in this phase. |
| Compiler and linker | **Confirmed:** build.config.mtk.aarch64 declares ARCH=arm64, AArch64 and compat cross prefixes, LLVM=1, LLVM_IAS=1. Captured PATH had GCC 14.2 and DTC 1.7.2, but no clang, ld.lld, or aarch64-linux-gnu-gcc. Nearby AURA prebuilts directories checked were absent. | GCC 14.2 does not satisfy the declared LLVM mode. Compiler version/path and Android compiler wrapper are unknown. The sibling .gcc config is zero bytes (SHA-256 e3b0c442…b855), so it supplies no alternate recipe. |
| DTB and DTBO board selection | **Confirmed:** oplus6895_21861.dts, oplus6895_21863.dts, and oplus6895_21861_T0.dts begin with /plugin/; they are overlay fragments. The generic MediaTek DTS Makefile does not list these Oplus fragments. Android.mk derives names from DTB_IMAGE_NAMES and DTB_OVERLAY_IMAGE_NAMES or alternate product variables. | **Unknown:** CPH2411 base DTS, exact 21862 overlay source/target, product selection, and packaging behavior. The .640 DTBO analysis identified project-21862 candidates 00/04/08 but not the active one. |
| Kernel and module outputs | **Inferred:** selected config and product rules determine built-in drivers, loadable modules, symbols, KMI and module packaging. Stock .640 module metadata does not prove compatibility with a future build. | Need target config, module list, vendor ABI expectations, and matching source before assessing output completeness. Preserve the incomplete module tree. |
| Android image packaging | **Confirmed target format:** boot and vendor_boot are v4; vendor_boot contains vendor ramdisk and MT6895 DTB table; DTBO is separate and multi-entry. | **Unknown:** supported packaging tools/commands, page/header arguments, compression, ramdisk handling, DTB ordering, and size budget for custom output. Stock image analysis is a reference, not a recipe. |
| Boot trust and recovery | **Confirmed from prior phases:** phone is locked and verified boot green; no OEM signing route for user-built Linux was found. | Buildability does not imply bootability. AVB acceptance, unlock consequences, rollback floors, and a complete device-specific restore path are separate gates. No boot is authorized here. |
| Host resources | **Confirmed from user-run inventory:** Debian 13.5/WSL2, 12 logical CPUs, 7.4 GiB visible RAM, 6.9 GiB available at capture, 2 GiB swap. WSL showed 951 GiB virtual free; C: had about 136.5 GiB physical free. | Recheck physical space and host state before any future approved build. Do not treat WSL virtual capacity as additional physical storage. |

## Required order before a future build decision

1. Reconcile .500 source provenance with OOS14 .640 without changing the checkout.
2. Locate already-existing product configuration and Android/MediaTek integration files; record paths and revisions.
3. Resolve CPH2411 defconfig, overlays, generated build-config inputs, build script, and compatible compiler/linker version.
4. Map the .640 DTBO candidate to the exact 21862 overlay and CPH2411 base-DTB product target.
5. Define a disposable output directory and expected artifacts, then review the proposed command and its write scope.
6. Treat packaging, AVB, unlock, recovery readiness, and any phone boot as separate decision gates.

## References

- [Exact build-recipe assessment](AURA_PHASE5_EXACT_KERNEL_BUILD_RECIPE.md)
- [Build readiness and blockers](AURA_PHASE5_BUILD_READINESS_AND_BLOCKERS.md)
- [Phase 4 source inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 5 evidence log](../logs/AURA_Phase5_ReadOnlyEvidence_20261208_204417.txt)
- [Phase 3 offline inventory](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [Phase 4 DTB/DTBO mapping](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md)
- [Phase 3 build-input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [OOS14 .640 boot-image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
