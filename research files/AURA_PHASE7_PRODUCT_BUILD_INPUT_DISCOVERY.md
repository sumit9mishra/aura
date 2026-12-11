# Project AURA Phase 7 — Product and Build Input Discovery

**Review date:** 8 December 2026  
**Scope:** Bounded read-only search of existing files under `/home/sumit/AURA` and `/mnt/c/AURA`, plus local source/Git metadata. No scripts were executed and no configuration was generated.

## Summary

The active Debian tree contains kernel-source integration helpers and MT6895 DTS files. It does **not** contain enough verified Android/MediaTek product inputs to select and reproduce a CPH2411 OOS14 `.640` kernel build. Project number `21862` occurs in generic DTS support lists, but no product-level mapping proves that any listed file or overlay is the handset's selected configuration.

## What exists

The target-associated checkout `/home/sumit/AURA/kernel/oneplus-10r-u14` contains:

- `Android.mk` and `kenv.mk`
- `scripts/gen_build_config.py`
- `kernel/configs/ext_modules.list`
- MT6895/Oplus DTS sources including `oplus6895_21861.dts`, `oplus6895_21863.dts`, and `oplus6895_21861_T0.dts`
- Other project DTS files, including `oplus6895_21143.dts` and `oplus6895_22801.dts`
- Android kernel build configuration templates recorded in earlier source inspection

The separate Ace Race repository also has Android kernel integration helpers and related MT6895 DTS material. Its ColorOS 12.1 commit identity does not make it the CPH2411 OOS14 `.640` product tree.

These are genuine kernel integration/source inputs, but not a complete Android platform/product build environment.

## What the project-number hits prove

The Phase 7 source-only search found the literal project value `21862` in:

- `platform_support_project = <21861 21862 21863 21641 21642>` and corresponding `match-projects` lists in several 21861/21863 DTS files in both local kernel trees
- An NFC DTSI property `chipset-21862 = "SN100T"`
- Previously recorded `.640` firmware metadata that associates the handset package with CPH2411 and project 21862

This confirms that 21862 is mentioned by existing firmware/source evidence and that some generic MT6895 DTS content declares support for that project family. It **does not** identify the CPH2411 product target, the selected base DTS/DTB, the active DTBO, the panel/touch configuration, or a `.640` build configuration. The generic DTS project-support list is not a product selection manifest.

## Missing or unverified inputs

No exact CPH2411/OP5566L1 `AndroidProducts.mk`, `BoardConfig.mk`, `device.mk`, product makefile, product manifest, or product-specific kernel configuration was discovered by the bounded path and content searches. The path search also found no verified:

- CPH2411 or project-21862 product-level defconfig / defconfig overlay values
- Named `.config` or proven MT6895 product defconfig
- `build/build.sh` or `build/build_abi.sh` in the target checkout
- `device/mediatek/build/core/build_dtbimage.mk` or `build_dtboimage.mk`
- Product values for `KERNEL_DEFCONFIG`, `KERNEL_DEFCONFIG_OVERLAYS`, `KERNEL_CONFIG_FILE`, `PLATFORM_DTB_NAME`, `PROJECT_DTB_NAMES`, or corresponding DTB/DTBO image-name variables
- CPH2411 `.640` build manifest connecting the kernel source, product config, toolchain, base DTB, and overlay package

The target checkout's `Android.mk` describes a platform integration flow: it consumes product-supplied kernel config values, invokes a build-config generator, expects kernel build wrappers, and includes Android/MediaTek DTB/DTBO packaging makefiles. The existence of the makefile and generator does not supply those external values/files. Earlier source inspection also records `build/build.sh` and `build/build_abi.sh` as absent from this checkout.

## Search method and limits

The active Debian image does not have `rg` (`rg: command not found` was recorded). A bounded `find` plus `grep` fallback searched source-like files while pruning `.git`, generated output, cache, and unrelated firmware/image directories; path searches were depth-limited. Exact search output is preserved in the Phase 7 evidence log. A negative result means **not found in the inspected workspace and search bounds**, not proof that such files do not exist elsewhere on the computer or upstream.

## Consequence for build readiness

The current workspace does not support a reproducible CPH2411 build recipe. Although kernel integration scaffolding is present, required product configuration, source release alignment, platform packaging files, build scripts, and a compatible recorded toolchain remain unresolved. No speculative command was supplied or run.

## Evidence

- [Phase 7 active WSL evidence log](../logs/AURA_Phase7_ActiveWSL_20261208_163954.txt)
- [Phase 4 CPH2411 DTB/DTBO mapping](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md)
- [Phase 5 build dependency map](AURA_PHASE5_BUILD_DEPENDENCY_MAP.md)
- [Phase 6 CPH2411 product config and DTB mapping](AURA_PHASE6_CPH2411_PRODUCT_CONFIG_AND_DTB_MAPPING.md)
- [Phase 6 standalone build feasibility](AURA_PHASE6_STANDALONE_BUILD_FEASIBILITY.md)

