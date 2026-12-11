# Project AURA Phase 7 — Build Readiness Decision

**Review date:** 8 December 2026  
**Target:** OnePlus 10R India CPH2411 / MT6895, OxygenOS 14 `.640`; bootloader remains locked.  
**Decision:** **Not ready for a reproducible build.** No kernel build or phone boot is authorized by this finding.

## Status of Phase 6 blockers

| Item | Status | Phase 7 evidence-based finding |
|---|---|---|
| Android / MediaTek product tree | **MISSING** | Active WSL workspace has kernel checkouts and Android kernel integration helpers, but no verified full Android product/device tree or selected product makefiles. |
| Exact CPH2411 product configuration | **MISSING** | No product target/config tying CPH2411 or OP5566L1 to kernel config and DTB/DTBO selection was found within the bounded workspace search. |
| Exact kernel defconfig | **MISSING** | No target product value or verified CPH2411/21862 defconfig path was discovered. |
| Product defconfig overlays | **MISSING** | `KERNEL_DEFCONFIG_OVERLAYS` is referenced by integration code, but no product-provided values were found. |
| Build scripts and integration | **PARTIALLY VERIFIED** | `Android.mk`, `kenv.mk`, `gen_build_config.py`, and `ext_modules.list` exist. The referenced `build/build.sh`, `build/build_abi.sh`, Android/MediaTek packaging makefiles, and product values are not established in the workspace. |
| Compiler and linker | **EXTERNAL DEPENDENCY REQUIRED** | GCC 14.2, GNU make 4.4.1, and DTC 1.7.2 exist. Clang, LLD, required LLVM utilities, AArch64 GNU tools, and ARM32 compatibility tools are absent from PATH and no in-tree compiler was found. The captured kernel config declares `LLVM=1` and `LLVM_IAS=1`. |
| Project 21862 base DTS/DTB mapping | **UNKNOWN** | DTS fragments list 21862 among supported projects; no evidence selects the CPH2411 base board or exact base DTB. |
| DTBO selection and packaging | **PARTIALLY VERIFIED** | Phase 4's `.640` DTBO analysis found candidate entries 00/04/08 with project 21862. The active entry, panel/touch match, product selection variables, and build packaging path remain unknown. |
| Kernel source provenance | **PARTIALLY VERIFIED** | The local kernel checkout is clean at the OnePlus CPH2411 OOS14 `.500` commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`. This verifies that local snapshot only. |
| `.500` to `.640` source relationship | **UNKNOWN** | The shallow local clone has no `.640` ref or identified delta. It cannot prove the upstream release state or a source relationship to the handset. |
| Standalone kernel build feasibility | **UNSUPPORTED BY CURRENT EVIDENCE** | Required board config, build wrapper, toolchain, product inputs, and DTB/DTBO packaging values are not present/verified; no reproducible invocation exists. |
| Whether a full Android tree is required | **UNKNOWN / EXTERNAL DEPENDENCY** | The available integration is Android make-based and references product/platform files. Evidence is insufficient to conclude whether a narrower supported build environment exists. |

## What became verifiable

- The already-open Debian/WSL2 session is operational and can inspect `/home/sumit/AURA`; the earlier `Wsl/E_ACCESSDENIED` did not prevent the user's existing shell from working.
- The active source tree has three Git repositories. The CPH2411 OOS14 kernel repo remains clean at the previously recorded `.500` commit. The vendor-module repo still has 9,812 status entries and was left untouched.
- Kernel integration helpers and several MT6895/Oplus DTS fragments exist locally.
- The 21862 literals found in DTS files are generic project-support/match lists, not proof of the selected CPH2411 product or base DTB.
- The Linux source tree and Windows-visible AURA project files are separate filesystem trees; source repositories are Linux-side and reports/firmware are Windows-side.

## Earliest useful next milestone

The minimum evidence gate is to locate an **already-held, verifiable OnePlus/Oplus CPH2411 OOS14 `.640` source/build manifest** that connects all of the following: exact kernel source revision, product defconfig and overlays, compiler/toolchain version, base DTS/DTB name, and DTBO project/panel selection plus packaging rules. Compare that manifest against the existing OTA/DTBO and preserved kernel checkout using read-only methods. If the matching release inputs are absent, record the source release as an external dependency rather than guessing a build.

This is a research milestone only. It does not authorize installing tools, downloading source, building, booting an image, or changing the handset. The phone remains locked on the OOS14 `.640` baseline, and the incomplete vendor-module checkout must remain untouched.

## Evidence and companion reports

- [Active WSL session inventory](AURA_PHASE7_ACTIVE_WSL_SESSION_INVENTORY.md)
- [Local Git provenance and refs](AURA_PHASE7_LOCAL_GIT_PROVENANCE_AND_REFS.md)
- [Product/build input discovery](AURA_PHASE7_PRODUCT_BUILD_INPUT_DISCOVERY.md)
- [Phase 7 active WSL evidence log](../logs/AURA_Phase7_ActiveWSL_20261208_163954.txt)
- [Phase 4 DTB/DTBO mapping](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md)
- [Phase 5 exact kernel build assessment](AURA_PHASE5_EXACT_KERNEL_BUILD_RECIPE.md)
- [Phase 6 standalone build feasibility](AURA_PHASE6_STANDALONE_BUILD_FEASIBILITY.md)

