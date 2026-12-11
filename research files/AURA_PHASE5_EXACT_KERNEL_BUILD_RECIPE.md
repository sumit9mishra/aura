# Project AURA Phase 5 — Exact Kernel Build Recipe Assessment

**Review date:** 8 December 2026  
**Target:** OnePlus 10R India CPH2411 / MT6895, OOS14 `.640`; bootloader locked.  
**Method:** Read-only review of the user-run Phase 4 source inspection log, the preserved Phase 3/4 reports, and existing local project notes. No build, packaging, installation, download, repository edit, or phone command was performed.

## Decision

**There is no exact, reproducible CPH2411 build command in the evidence.** The captured `Android.mk` reveals the intended Android/MediaTek integration flow, but it depends on product variables, a build configuration generator, kernel build scripts, and MediaTek DTB/DTBO makefiles that are not established as available in this workspace. The referenced `build/build.sh` and `build/build_abi.sh` are absent from the preserved kernel checkout. The exact config and toolchain path are not resolved.

The source checkout is verified at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, subject `Synchronize code for OnePlus CPH2411_14.0.0.500(EX01)…`; the user-run inventory reports zero Git status entries. This proves a clean `.500` source snapshot, **not** correspondence with the handset’s `.640` kernel `5.10.198-android12-9-o-gde711a41f199`. The project-record search found no `.640` source commit or documented `.500`→`.640` source diff.

## What the captured source says

Source root: `/home/sumit/AURA/kernel/oneplus-10r-u14`, branch `oneplus/mt6895_u_14.0.0_10r`.

### Toolchain declaration

`build.config.mtk.aarch64` declares:

- `ARCH=arm64` (line 1)
- `CROSS_COMPILE=aarch64-linux-gnu-` and `CROSS_COMPILE_COMPAT=arm-linux-gnueabi-` (lines 2–3)
- `LLVM=1` and `LLVM_IAS=1` (lines 4–5)
- `KERNEL_DIR=kernel-5.10` (line 7)

The same file comments out `DEFCONFIG=defconfig` and candidate paths for `CLANG_PREBUILT_BIN` / `BUILDTOOLS_PREBUILT_BIN`. It does not pin an active Clang version or show an existing compiler path. The sibling `build.config.mtk.aarch64.gcc` is **zero bytes** (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Debian has GCC 14.2 on `PATH`, but no `clang`, `ld.lld`, or `aarch64-linux-gnu-gcc`; GCC 14 alone does not satisfy the config’s explicit LLVM mode.

The Phase 4 inspection script checked the two nearby prebuilt roots `/home/sumit/AURA/kernel/oneplus-10r-u14/prebuilts` and `/home/sumit/AURA/prebuilts`; neither directory exists. This does not rule out tools elsewhere on the machine, but no supported compiler path/version is proven.

### Android build orchestration

`Android.mk` is not a standalone shell recipe. Its captured source contains these dependency edges:

| `Android.mk` line(s) | Source evidence | Effect |
|---:|---|---|
| 8 | `include $(LOCAL_PATH)/kenv.mk` | Requires the kernel environment makefile in the Android integration context; its presence/content was not captured |
| 14–21 | Uses `KERNEL_DEFCONFIG`, config overlays and `build_config_file`; depends on `scripts/gen_build_config.py` and `kernel/configs/ext_modules.list`; runs the generator | Product config and generator inputs/availability are unresolved |
| 27–29 | Depends on `kernel/build/*.sh`; invokes `./build/build.sh` with `BUILD_CONFIG`, `OUT_DIR`, `DIST_DIR` and other variables | `build/build.sh` is absent from this checkout; no exact generated config or valid invocation is available |
| 55–70 | Selects `build/build.sh` or conditionally `build/build_abi.sh`; sets `SKIP_DEFCONFIG=1`, with `LTO=thin` in one branch | ABI-monitor/build-variant/product conditions are not supplied; both named build scripts are absent from the checkout |
| 110–115 | Reads `DTB_IMAGE_NAMES` and `DTB_OVERLAY_IMAGE_NAMES` from `KERNEL_CONFIG_FILE`, then includes MediaTek image makefiles | Exact DTB/DTBO names and `KERNEL_CONFIG_FILE` are external/unresolved |
| 127–130 | Alternative path uses `PLATFORM_DTB_NAME` and `PROJECT_DTB_NAMES`, then includes DTB/DTBO makefiles | Required product variables and external makefiles are not established |

The source contains an integration **template**, not enough values to turn into a supported invocation. A guessed `make`, `build.sh`, `defconfig`, or DTB-packaging command would omit required product inputs and may write into the preserved checkout; none was run.

## Configuration and board selection

The inventory found `Android.mk`, `build.config.mtk.aarch64`, `build.config.mtk.aarch64.gcc`, and the 21861/21863/T0 DTS files. It reported no `build/build.sh`, `build/build_abi.sh`, root `.config`, or `arch/arm64/configs/mt6895_defconfig`; the filename search for `*6895*`, `*oplus*`, `*pickle*`, `*mtk*`, and `*mediatek*` config candidates returned no entries. The active build config has only a commented generic `DEFCONFIG=defconfig`; no CPH2411 product defconfig was proven.

The inspected board files begin with `/plugin/;` (`oplus6895_21861.dts:7`, `oplus6895_21863.dts:7`, `oplus6895_21861_T0.dts:7`), so they are overlay fragments, not complete base-board DTS files. Their charge includes differ (`:12`): `oplus_charge_21861.dtsi`, `oplus_charge_21863.dtsi`, and `oplus_charge_21642_evt.dtsi`, respectively. The generic `arch/arm64/boot/dts/mediatek/Makefile` lists evaluation boards at lines 2–16 and does not list these Oplus fragments. Android product variables and MediaTek packaging makefiles determine their selection; the CPH2411 base DTB and 21862 selection are not resolved.

Phase 4’s offline `.640` DTBO mapping remains useful but does not supply build variables: entries 00/04/08 support project 21862, while the active entry, base-board DTS, and physical panel are unknown. See [the Phase 4 DTB/DTBO report](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md).

## Exact recipe status

The nearest source-derived sequence is: Android platform evaluates this `Android.mk`; platform/product configuration supplies kernel defconfig and overlay variables; `gen_build_config.py` creates a generated config; the kernel build script compiles to the provided output/dist paths; MediaTek image makefiles build DTB/DTBO from product names. **This is descriptive only.** Required generator/build files, config values, compiler path, full platform tree, board selection, and `.640`-aligned source are not all verified. Therefore no command is safe or reproducible to execute from the present evidence.

## Evidence and references

- [Phase 4 source inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 5 read-only evidence log](../logs/AURA_Phase5_ReadOnlyEvidence_20261208_204417.txt)
- [User-run source inventory](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [Phase 3 kernel source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Phase 3 build-input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [OnePlusOSS MT6895 source repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895)
- [Recorded OnePlus CPH2411 OOS14 branch](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895/tree/oneplus/mt6895_u_14.0.0_10r)
- [AOSP kernel build documentation](https://source.android.com/docs/setup/build/building-kernels)
