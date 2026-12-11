# Project AURA Phase 4 — OnePlus Kernel Build Recipe Status

**Date:** 8 December 2026  
**Target:** CPH2411 / MT6895, current OOS14 `.640`; preserved OnePlus Android 14 vendor source last recorded at `.500`.  
**Decision:** There is not enough verified evidence to publish a safe, exact build command. This report records the verified inputs, gaps, and the sequence needed to produce a reproducible recipe. No build was run.

## Why a concrete command is not yet valid

The retained local inspection identifies the official OnePlus MT6895 kernel repository and branch `oneplus/mt6895_u_14.0.0_10r`, last recorded at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, whose subject names `CPH2411_14.0.0.500(EX01)`. The target phone and reconstructed package are `.640`; there is no verified source commit or diff tying the checkout to `.640`.

The user-run inventory confirms generic `build.config.mtk.aarch64` and `.gcc` files plus `Android.mk`, but no standalone `build/build.sh`, `build/build_abi.sh`, root `.config`, or `arch/arm64/configs/mt6895_defconfig`. It confirms the 21861, 21863, and 21861_T0 DTS files exist. The inventory does not include file contents, compiler selection, product mapping, DTB packaging, or external build dependencies. PATH reports GCC 14.2 but lacks Clang/LLD and `aarch64-linux-gnu-gcc`; this does not rule out a compiler bundled elsewhere.

AOSP documents Kleaf/Bazel for Android common-kernel workflows and notes that generic `build/build.sh` is not supported for Android 14 and later. That does not establish that this downstream vendor 5.10 branch uses Kleaf, nor that generic AOSP build commands can build OnePlus's product artifacts. The fork's own build files must decide the recipe.

## Build inputs: current evidence

| Input | Status | Evidence |
|---|---|---|
| Kernel source identity | Partial | User-run inventory confirms branch `oneplus/mt6895_u_14.0.0_10r`, commit `.500`, and clean status; source content is not yet inspected |
| Exact source alignment to `.640` | Missing | Last recorded source commit is `.500`; no verified diff/commit match |
| CPH2411 defconfig/product config | Missing | No validated config or product mapping |
| Vendor build entry point | Unknown | Generic config/Android.mk exist; supported invocation unresolved |
| Compiler/linker and versions | Partial | GCC 14.2 is on PATH; Clang/LLD/AArch64 GCC are not. Config contents and bundled compilers remain uninspected |
| External Android/MediaTek build tree | Partial | Prior `Android.mk` inspection points outside the kernel checkout; exact required tree/revision unavailable. The prepared inspection searches for `build_dtbimage.mk` |
| Board DTB selection and target | Unknown | Generic DTS makefiles did not list Oplus board files in prior inspection; vendor build route may be external |
| CPH2411 DTBO reference | Available, selection unknown | Exact `.640` image has 19 entries; entries 00/04/08 reference project 21862 but active entry is not proven |
| Boot packaging baseline | Available as stock reference | `.640` boot v4, vendor_boot v4 with embedded MT6895 DTB; does not prove a custom Linux image layout |
| Vendor module dependencies | Incomplete | Separate preserved module checkout is dirty with 9,812 historical status entries; do not repair it |

## Recipe-development sequence

1. The user-run inventory is complete; see [the dated log](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt). It establishes WSL resources, tools, and the current Git states without changing either checkout.
2. Run the reviewed [Phase 4 source inspection script](AURA_PHASE4_SourceBuildInspection.sh) from the existing Debian terminal. It captures build metadata, DTS selection references, and possible external compiler/build files; its only write is a timestamped log under `C:\AURA\logs`.
3. Record the exact source commit and clean/dirty status of both repositories; leave the incomplete module checkout untouched.
4. Identify a CPH2411 product config, exact config target, compiler/linker revision, required Android/MediaTek tree and revision, and supported environment variables. Confirm whether the source is `.500`-only or matches `.640`.
5. Resolve the CPH2411 base-DTB target and DTB packaging path. Compare the generated board data against retained `.640` DTB/DTBO facts; do not choose a panel or overlay from project metadata alone.
6. Only after the above inputs are documented, request authorization for a host-only build. Use a separate output directory outside both source checkouts, cap parallel jobs based on measured available RAM, and capture the full build log. Do not run `clean`, `mrproper`, or any command that modifies the preserved source tree.
7. Inspect produced artifacts and record hashes/config provenance. A successful Android vendor-kernel build would still not demonstrate a native Linux rootfs, working hardware, or an allowed phone boot path.

Until these gates are satisfied, commands such as generic `make defconfig`, `make ARCH=arm64`, or guessed `build/build.sh` invocations are **not approved recipes** and should not be run.

## References

- [OnePlusOSS MT6895 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895)
- [Recorded OnePlus 10R Android 14 branch](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895/tree/oneplus/mt6895_u_14.0.0_10r)
- [AOSP kernel build instructions](https://source.android.com/docs/setup/build/building-kernels)
- [AOSP kernel branch/build-system support table](https://source.android.com/docs/setup/reference/bazel-support)
- [Phase 3 build-input gap report](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [Phase 3 source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Phase 4 source-state report](AURA_PHASE4_KERNEL_SOURCE_STATE.md)
