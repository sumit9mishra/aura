# Project AURA Phase 6 — Standalone Kernel Build Feasibility

**Review date:** 8 December 2026  
**Target:** OnePlus 10R CPH2411 / MT6895, OOS14 .640.  
**Decision:** No reproducible standalone build is supported by the currently inspectable local evidence. No build was attempted.

## Requirement classification

| Requirement | Classification | Evidence / gap |
|---|---|---|
| Source provenance | **PARTIALLY VERIFIED** | Recorded clean .500 commit exists in saved Phase 4 inspection evidence; .640 source alignment is unverified. |
| Exact CPH2411 product target | **MISSING in inspected scope** | No Android/device/vendor product tree or target makefile in Windows-visible C:\AURA; direct WSL search unavailable. |
| Exact defconfig | **MISSING in inspected kernel inventory** | Prior inspection found no named MT6895 defconfig or root .config; no CPH2411 defconfig input is recorded. |
| Configuration overlays | **UNKNOWN / MISSING in inspected scope** | Android.mk expects product-supplied defconfig and build-config overlays; exact values/files were not captured. |
| Compiler/linker | **MISSING from captured build PATH; elsewhere UNKNOWN** | Prior WSL inventory found GCC 14.2 and DTC 1.7.2 but no Clang, LLD, or AArch64 GNU cross compiler. Active build config declares LLVM=1 and LLVM_IAS=1. |
| Android/MediaTek integration | **EXTERNAL DEPENDENCY REQUIRED for inspected Android.mk route** | Android.mk includes kenv.mk and MediaTek DTB/DTBO makefiles, and consumes product variables. Those product-tree files/values were not found in searched AURA roots. |
| Kernel build scripts | **MISSING from inspected checkout** | Phase 4 inventory recorded no build/build.sh or build/build_abi.sh. No script was executed. |
| Base DTB selection | **UNKNOWN** | No CPH2411 base-DTB source or product selection identified. |
| Project 21862 overlay selection | **PARTIALLY VERIFIED** | .640 DTBO contains 21862 candidate entries 00/04/08; source/product mapping and active candidate remain unknown. |
| DTB/DTBO packaging | **EXTERNAL DEPENDENCY REQUIRED / UNKNOWN** | Android.mk points to MediaTek packaging makefiles absent from searched AURA roots; no standalone packaging procedure recorded. |
| Modules and ABI | **PARTIALLY VERIFIED** | Stock .640 module metadata exists, but vendor-module checkout has 9,812 status entries and is preserved untouched. Compatibility with a new kernel is unknown. |
| Host RAM/storage | **PARTIALLY VERIFIED, historical capture** | User-run inventory recorded 7.4 GiB WSL-visible RAM and 2 GiB swap. It showed about 136.5 GiB physical free on C: at that time; these values must be rechecked before any future build. |

## Answers to the build questions

### A. Can the kernel build reproducibly from confirmed local files alone?

**No, not from the confirmed evidence.** The specific source checkout is in WSL and is inaccessible to this session. More importantly, the recorded checkout lacks the named kernel build scripts and does not have a proven CPH2411 defconfig, product configuration, LLVM toolchain path, or 21862 DTB/DTBO selection. The evidence is insufficient for a reproducible command.

### B. What exact inputs are missing?

1. Direct read-only inventory of the existing WSL AURA tree and Git refs.
2. Source provenance tying a commit/config to the .640 target, or a documented compatibility boundary.
3. CPH2411 product target and values for kernel defconfig, config overlays, and build config.
4. Compatible compiler, linker, wrappers, and their exact version/path.
5. Required build scripts and their revisions.
6. Base DTB, selected 21862 overlay source, and the product files that choose them.
7. MediaTek packaging makefiles and their dependencies.
8. Kernel module/config/ABI mapping for the target.

### C. Is a full Android tree required?

**Unknown.** The inspected Android.mk route consumes Android product variables and includes Android/MediaTek makefiles. That establishes dependencies for this integration route, not proof that a full Android source tree is required for every possible kernel-only build. Conversely, no local standalone procedure is documented, and the referenced build scripts are absent from the inspected checkout. Do not initiate a large Android tree sync based on this evidence.

### D. Can a bounded future workspace preserve existing sources?

**Yes, as a future plan only.** If source/config/toolchain requirements are resolved and a build is later approved, direct all generated output to a new disposable output directory separate from both preserved source checkouts and OTA artifacts. Recheck C: physical capacity first. No directory was created in Phase 6.

### E. Single most efficient next milestone

Obtain a read-only inventory from the already-existing Debian/WSL session covering existing Android/MediaTek/Oplus/product/prebuilt roots and repository refs under /home/sumit/AURA. The current agent session cannot reach WSL due Wsl/E_ACCESSDENIED. Do not repair WSL, download sources, or alter either checkout. This inventory would establish whether the missing configuration exists locally before any build decision.

## Recommendation and safety state

Do not build, package, or prepare a boot image. Keep the incomplete vendor-module checkout untouched and retain the locked OOS14 .640 baseline. A future kernel build proposal should identify exact source, config, toolchain, scripts, output directory, expected artifacts, and write scope before a separate approval. Any bootloader, AVB, recovery, or phone operation remains a different decision gate.

## Evidence

- [Phase 6 local product-tree discovery](AURA_PHASE6_LOCAL_PRODUCT_TREE_DISCOVERY.md)
- [Phase 6 CPH2411 product config and DTB mapping](AURA_PHASE6_CPH2411_PRODUCT_CONFIG_AND_DTB_MAPPING.md)
- [Phase 6 kernel source provenance](AURA_PHASE6_KERNEL_SOURCE_PROVENANCE.md)
- [Phase 6 bounded local inventory log](../logs/AURA_Phase6_LocalProductConfigDiscovery_20261208_2150.txt)
- [Phase 4 source/build inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 5 build readiness report](AURA_PHASE5_BUILD_READINESS_AND_BLOCKERS.md)
- [Phase 4 bounded build feasibility](AURA_PHASE4_BOUNDED_KERNEL_BUILD_FEASIBILITY.md)
- [Phase 3 build-input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [Phase 3 offline host inventory](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
