# Phase 3 - CPH2411 Kernel and Boot Build-Input Gap Analysis

**Reviewed:** 8 December 2026  
**Purpose:** Inventory what a future CPH2411 native Linux build needs, using the preserved source and verified `.640` OTA records. No source checkout or phone was changed.

**Status key:** Available = directly present in the Windows workspace or documented current record; Partial = evidence exists but not enough to build safely; Missing = not found/created; Unknown = requires source or device inspection.

| Build input | Status | Current evidence and why it matters |
|---|---|---|
| CPH2411 kernel source | **Partial** | Exact OnePlus MT6895 Android 14 branch recorded at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, subject `.500`; current `.640` kernel is `5.10.198-android12-9-o-gde711a41f199`. WSL tree currently inaccessible. Source/version provenance must be rechecked before build. |
| `.640` matching source | **Missing / unknown** | No exact `.640` source commit or diff-to-`.500` has been verified. A matching `uname -r` string is not a source identity proof. |
| Device defconfig | **Missing** | Last inspection found no `mt6895_defconfig`, root `.config` or other verified CPH2411 config. Without it, required drivers, built-ins, module ABI and memory/boot assumptions are unknown. |
| Product build config / invocation | **Partial** | Generic `build.config.mtk.aarch64*` and `Android.mk` were reported; exact supported entry point, environment variables, toolchain selection and OnePlus board mapping are unresolved. AOSP's generic Android 14 docs do not replace vendor instructions. |
| Build toolchain | **Partial / stale** | Historical Debian packages include GCC 14.2 and baseline kernel build tools. No current tool inventory; Clang/LLVM or vendor prebuilt compiler version is unverified. Vendor kernels can depend on exact compiler and linker behavior. |
| Host build environment | **Unknown now** | Debian WSL2 was previously configured, but current `wsl.exe` calls fail with `Wsl/E_ACCESSDENIED`. No live CPU, RAM, filesystem or free space check could be completed. |
| Kernel headers / Kbuild | **Partial** | Kernel source includes generic Kbuild and headers per prior repository inspection, but selected configuration and external Android build files are not confirmed. |
| Device tree source | **Partial** | Family DTS files for projects 21861/21863/T0 and `pickle` support were inspected historically. CPH2411 project ID 21862 maps into relevant 21861 project support in some source; that does not prove the exact full board DTB selection. |
| DTB build target / packaging | **Unknown** | Generic Mediatek DTS Makefile did not list the vendor Oplus MT6895 DTS entries. Exact vendor DTB selection/concatenation and placement in vendor_boot has not been found. |
| DTBO | **Available as reference; selection unknown** | Phase 2 reconstructed the `.640` 19-entry DTBO and matched its OTA hash. Active overlay/entry for the phone is not confirmed; source overlays are not a build recipe. |
| Boot image format | **Available as reference** | `.640` `boot.img` is Android v4 with a compressed kernel and Android ramdisk; `vendor_boot.img` is v4 with vendor ramdisk, table and DTB. This identifies reference layout, not acceptance of a Linux image. |
| Bootloader fixup contract | **Unknown / critical** | Mainline xaga bring-up reports stock LK expects Android DT fixup nodes and cannot boot that DT; it relies on LK to set memory, reserved firmware carveouts and command line. That finding is specific to xaga, but makes CPH2411 LK fixups an early required investigation. |
| AVB/signing and boot route | **Blocked / unknown** | Current phone is locked/green; no OnePlus user signing route for Linux, and CPH2411 `fastboot boot` remains unknown. No boot environment may be generated or tried under current instructions. |
| Vendor kernel modules | **Partial / unsafe checkout** | Module repository `.500` HEAD is recorded but its checkout has 9,812 existing changes, mostly deletions. It is not a usable clean dependency source; preserve it without repair/reset. |
| `.640` vendor/ODM/module images | **Available reference set** | OTA contains vendor, ODM, vendor_dlkm, odm_dlkm, and firmware partitions with verified target hashes. They identify Android dependencies, not Linux-compatible modules or redistribution rights. |
| Firmware binaries | **Available as OTA targets; Linux use unknown** | Modem, audio, GPU/APE and other firmware partitions are present in the OTA. Firmware paths, loader interfaces, calibration, licensing and Linux compatibility are unresolved. Do not extract/replace firmware without a separate safe plan. |
| Kernel command line / bootconfig | **Partial** | `.640` Android images parsed; boot image command line is empty in its v4 field, vendor_boot bootconfig size is zero. LK-generated fixups and runtime Android properties may add arguments; exact CPH2411 Linux command line is unknown. |
| Linux initramfs | **Missing** | No Linux init, early device setup, storage mount, module/firmware loader or root handoff has been designed or built. Android ramdisks use Android init/vendor semantics. |
| Linux root filesystem | **Missing** | No Debian/Mobian rootfs, package set, init system, users, security policy, update path or storage layout is created. |
| Android vendor dependencies | **Partial, mostly not reusable directly** | Wi-Fi/BT/audio/camera/modem/display modules depend on Oplus/MediaTek Android components and proprietary interfaces. Linux userspace cannot assume Android HAL/Bionic services. |
| Artifact provenance / hashes | **Available for OTA targets** | `Recovery/OOS14_Phase2_20261208/partition_manifest.csv` records 42 target size/hash matches. Kernel-source and build-output hashes/logs remain to be established for future builds. |
| Boot/recovery plan | **Partial** | Verified `.640` OTA is retained and internally reconstructed, but is not full-device calibration backup or tested hard-brick restore. See Phase 2 unlock checklist. |

## Minimum gates before a kernel build

1. Restore read-only WSL access; rerun the inventory script and save its dated log.
2. Reconfirm local Git branch, commit and status for both repos without editing either; especially preserve the 9,812-entry vendor checkout.
3. Locate the branch-specific OnePlus build command, config/defconfig, toolchain revision, external build dependencies and DTB packaging path.
4. Establish source target alignment: identify whether `.500` source can be used for `.640`, or obtain a documented matching commit by an explicitly approved method. Do not silently pull or clone.
5. Identify board DTB/DTBO selection for project 21862, required LK-created memory/reserved-memory nodes and exact firmware/module map.
6. Only after those are available, estimate storage and job count; request user approval before a kernel build or new large artifacts.

## Current determination

The confirmed OTA reference set is unusually useful for packaging research, but the kernel build input chain is incomplete. A CPH2411 `.640` build is **not presently demonstrated**. Native Linux is a separate port: it needs an initramfs/rootfs and upstream or ported drivers, not simply the Android image recipe.

## Sources

- [AOSP kernel build docs](https://source.android.com/docs/setup/build/building-kernels) and [supported build systems](https://source.android.com/docs/setup/reference/bazel-support)
- [Linux kernel tool requirements](https://docs.kernel.org/process/changes.html)
- [AOSP boot / vendor_boot](https://source.android.com/docs/core/architecture/partitions/generic-boot) and [vendor_boot format](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)
- [Microsoft WSL file performance guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems)
- [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md), [`AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md`](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md), [`AURA_NATIVE_LINUX_BOOT_GAP_ANALYSIS.md`](AURA_NATIVE_LINUX_BOOT_GAP_ANALYSIS.md).
