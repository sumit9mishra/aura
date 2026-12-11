# Phase 3 - Kernel Source Assessment

**Review date:** 8 December 2026  
**Target:** OnePlus 10R India CPH2411 / OP5566L1, MT6895, OOS14.0.0.640(EX01), locked/green.  
**Scope:** Offline assessment only. No phone boot, image build, source reset, package installation or download was performed.

## Access limitation and evidence basis

The active C:\AURA project tree is readable, but this session cannot read the Debian source checkout: both `wsl --list --verbose` and `wsl -d Debian ...` return `Wsl/E_ACCESSDENIED`. Windows WMI inventory calls also return access denied. I did not retry with elevated access or alter WSL. The code-specific facts below are therefore marked as **last recorded local inspection** from the project master context and feasibility report. Current checkout integrity, current WSL tools/resources and source file contents could not be rechecked in this phase.

## Source identity and alignment

| Item | Last recorded evidence | Assessment |
|---|---|---|
| Official repository | [OnePlusOSS `android_kernel_5.10_oneplus_mt6895`](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) | Manufacturer-published Android vendor kernel source |
| Branch | `oneplus/mt6895_u_14.0.0_10r` | Exact 10R CPH2411 Android 14 branch name |
| Local path | `/home/sumit/AURA/kernel/oneplus-10r-u14` | Current visibility blocked by WSL error |
| Pinned commit | `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`; subject says `CPH2411_14.0.0.500(EX01)` | Source aligns to `.500`, not the current `.640` package |
| Running/package kernel | `.640` boot image identifies `5.10.198-android12-9-o-gde711a41f199` | Same Android 5.10/KMI family label does not prove identical source/config/vendor ABI |
| Related vendor modules | [OnePlusOSS MT6895 vendor module repository](https://github.com/OnePlusOSS/android_vendor_mediatek_kernel_modules_mt6895); local branch record is the same `oneplus/mt6895_u_14.0.0_10r` | Separate source and dependency set; last recorded HEAD `13ad47ca8d7340a4f41abe8a62c962c33f62739d`, `.500` snapshot |

The exact `.640` OTA supplies target `boot`, `vendor_boot`, DTBO, vendor/ODM, vendor_dlkm/odm_dlkm and firmware references; it does not turn the `.500` source checkout into an exact `.640` build tree. Details are in [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md).

## Completeness and buildability

**Conclusion: a CPH2411 `.640` kernel build is not currently reproducible from the verified inputs.** This is not a failed build: no build was run, and the build recipe/configuration has not been established.

Last recorded source inspection found:

- The checkout contains vendor MTK kernel code, OnePlus/Oplus device-tree sources and generic `build.config.mtk.aarch64*` files.
- It does **not** contain standalone `build/build.sh`, `build/build_abi.sh`, root `.config`, or `arch/arm64/configs/mt6895_defconfig`.
- `Android.mk` and generic build configs were present, but the exact OnePlus board configuration, invocation, external Android/MediaTek build-tree dependencies and DTB packaging path were unresolved.
- `arch/arm64/boot/dts/mediatek/` includes family sources such as `oplus6895_21861.dts`, `oplus6895_21863.dts` and `oplus6895_21861_T0.dts`. The generic Mediatek Makefile did not list these Oplus DTS files; board DTS selection may occur in a vendor build path not found in prior inspection.
- The vendor-module checkout `oneplus-vendor-mtk-u14` had 9,812 existing status entries, mostly tracked deletions. That state is preserved. Do not reset, clean, restore, repair or build in that checkout.

The Linux kernel's ordinary Kbuild system can cross-compile ARM64 from x86-64 using LLVM (`make LLVM=1 ARCH=arm64`) or a suitable GNU cross toolchain. That generic fact does not identify the toolchain, config, external modules or packaging expected by this Android 14 OnePlus branch. AOSP notes that `build/build.sh` is not supported for Android 14 and later in its general kernel workflow; that does not settle OnePlus's fork-specific path. Do not run generic `defconfig` and call the result a CPH2411 kernel.

## Build tools and environment

Last recorded Debian WSL setup: Debian 13.5 (Trixie), x86-64, GCC 14.2, Git 2.47.3, Python 3.13.5, DTC 1.7.2, and baseline packages including make/build-essential, bc, bison, flex, OpenSSL/libssl, libelf, pahole/dwarves, rsync, cpio, xz, zstd and file. These are historical observations, not a live Phase 3 check. Clang/LLVM version, matching MediaTek/OnePlus prebuilt toolchain, required environment variables and build-time dependencies are **unknown**. The WSL inventory script created for a later read-only run is [`scripts/AURA_Phase3_OfflineInventory.sh`](scripts/AURA_Phase3_OfflineInventory.sh); it was not run because WSL access was denied.

The WSL host's recorded Linux kernel (`6.18.58.1-microsoft-standard-WSL2`) is the laptop's virtualization kernel, not the OnePlus kernel and not part of the target build.

## Android vendor kernel versus AURA Linux kernel

| Kernel type | What it means | What it proves here |
|---|---|---|
| Android vendor kernel | OnePlus/MediaTek 5.10 tree, Android-specific config/patches, vendor modules and vendor DT/build packaging | Closest available device source; not yet a reproducible `.640` build |
| Android-compatible custom kernel | A kernel packaged in Android v4 boot/vendor_boot and matched with Android vendor modules, AVB/slot/OTA rules | Community Android projects show an Android image workflow; still no native Linux board support |
| Native Linux-capable kernel | Kernel plus selected CPH2411 DTB/DTBO, compatible firmware/driver stack, early initramfs, Linux rootfs and working mobile hardware | No CPH2411 native port or validated boot artifact currently exists |

Some generic Linux code from the vendor tree might be reusable, but Android modules can require vendor KMI symbols, Android-specific interfaces, proprietary firmware and Android userspace services. Mainline suitability requires driver porting/upstream support and a board description; changing the rootfs alone is insufficient.

## Determination

- **Can the current repository be compiled as some kernel?** Unknown without source access, a valid config and the intended toolchain; a generic Kbuild build is technically plausible but unproven.
- **Can it be compiled reproducibly as the current CPH2411 `.640` kernel?** No, not with the currently verified inputs: source snapshot is `.500`, product config/build invocation and exact dependencies are missing.
- **Can it be adapted for native Linux?** In principle parts may be reused, but no evidence supports a working adaptation yet. Board DT/boot fixups, proprietary modules, driver gaps, initramfs/rootfs and locked boot path remain blockers.
- **Was a build attempted?** No. Package installation, source download, WSL configuration and all builds remain outside authorization.

## Sources and local evidence

- [OnePlusOSS MT6895 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895)
- [OnePlusOSS vendor module repository](https://github.com/OnePlusOSS/android_vendor_mediatek_kernel_modules_mt6895)
- [AOSP kernel build documentation](https://source.android.com/docs/setup/build/building-kernels)
- [AOSP kernel build-system support by branch](https://source.android.com/docs/setup/reference/bazel-support)
- [Linux arm64 Clang/LLVM cross-compilation](https://docs.kernel.org/kbuild/llvm.html)
- [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md), [`Project_AURA_Master_Context_2026-12-07.md`](Project_AURA_Master_Context_2026-12-07.md), [`Project_AURA_Progress_2026-12-08.md`](Project_AURA_Progress_2026-12-08.md).
