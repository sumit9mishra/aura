# Phase 3 - Offline Build Preparation Workflow

**Reviewed:** 8 December 2026  
**Purpose:** Define a reproducible, non-destructive sequence for preparing CPH2411 kernel and native Linux artifacts. This document is a plan; no build, download, package installation or phone operation was performed.

## Safety and preservation rules

- Keep the phone on locked, verified OOS14.0.0.640(EX01).
- Do not enter Fastboot or recovery, unlock, root, flash, wipe, change slots, boot an image or write partitions.
- Do not reset, clean, restore or repair the incomplete vendor-module checkout.
- Treat existing source trees and OTA reconstruction as reference inputs. Build only in a new, separate output directory after approval.
- Ask before package installation, large downloads, source acquisition, system configuration changes or any kernel build.
- Save small logs/reports in C:/AURA; keep build trees in the WSL Linux filesystem for performance.

## Stage 0 - Reopen access and take a read-only inventory

When WSL is accessible, run the already-created scripts/AURA_Phase3_OfflineInventory.sh. It writes a uniquely dated inventory log under C:/AURA/logs and reports host resources, tool versions, repository branch/commit/status counts, selected source-file presence and visibility of the OTA artifacts. It does not call ADB or Fastboot, install packages, download, build or edit source.

Review the script before running it. Its output reports the vendor repository status count, not individual file names, to avoid flooding the report. If WSL remains inaccessible, record the failure and continue only with the Windows-side reports; do not elevate or alter WSL configuration without approval.

## Stage 1 - Freeze and identify source inputs

For each existing repository, record its resolved path, origin URL, branch, exact HEAD, commit subject, tracked/untracked status counts and a source manifest. Save this output outside the repository. Do not use reset, clean, checkout, pull, fetch or submodule update during inventory.

The kernel commit last recorded is 6cb69107b8155aa2de3bbfc262a73d4fef61a5d4, an OOS14.500 snapshot. The phone and Phase 2 target images are OOS14.640. The vendor-module tree has 9,812 recorded status entries and is explicitly not to be repaired. Reconfirm without changing it when WSL is available.

## Stage 2 - Prove the branch-specific build recipe

Before compilation, locate authoritative instructions in the repository or OnePlus build metadata for:

1. build entry point and environment variables;
2. CPH2411/21862 product configuration and defconfig;
3. compiler, linker and required host-tool versions;
4. external Android/MediaTek source dependencies;
5. kernel configuration fragments and generated headers;
6. selected DTB target and overlay generation/selection;
7. module ABI, symbol versions and packaging rules;
8. boot-image version, ramdisk format, command line and bootconfig requirements.

Record the exact source revision for every input. Generic AOSP documentation is a reference; it does not substitute for the fork-specific OnePlus recipe. Android 14-era vendor trees may use different build orchestration, so do not assume that a generic build/build.sh workflow applies.

## Stage 3 - Reconcile reference firmware and board data

Use the already verified OTA target directory as read-only reference data. Confirm its manifest and hashes, then map boot, vendor_boot, DTBO, vbmeta, vendor, ODM and firmware/module targets. Keep the internal OTA signature consistency result distinct from external OnePlus trust-anchor validation.

Map project 21862 to the exact DTS, DTB, DTBO entry, panel/touch configuration, memory reservations and LK fixups. The active DTBO entry and bootloader fixup schema remain unknown. The upstream xaga Linux series reports a modified LK was needed for its test DT; obtain CPH2411-specific evidence rather than copying the xaga assumptions.

## Stage 4 - Prepare an isolated build tree

Only after the user approves a build:

- use a new output directory outside both source repositories;
- copy or export only the proven source/config inputs, or use a separate worktree/copy without altering the preserved checkouts;
- record source and configuration hashes;
- set a conservative parallel job count based on live memory and CPU inventory;
- log the full command, environment, tool versions, start/end times and exit status;
- stop on missing configuration or unexpected source modifications.

Do not install missing packages or fetch tools as part of this stage unless separately approved. The kernel and native Linux port may need different output trees and configurations.

## Stage 5 - Separate build targets

### Android kernel reference build

Goal: reproduce the relevant OnePlus vendor-kernel artifact with a documented branch-specific config and packaging path. This checks the source toolchain and build recipe; it does not establish native Linux support.

### Native Linux bring-up build

Goal: incrementally build the selected kernel/DTB and a minimal Linux initramfs for offline inspection. Keep Android vendor modules and firmware marked as dependencies with known ABI/licensing requirements; do not assume they work under Linux.

Never substitute generic defconfig output for the missing CPH2411 board config. If the build cannot identify board/DT targets or generates unresolved symbols, stop and document the blocker rather than patching the preserved source in place.

## Stage 6 - Artifact inspection, still off-device

For each approved output, save SHA-256, file size, build log, config, compiler version, DTB/DTBO identity and image-header metadata. Use available parsers to inspect the boot image and compare layout against the OOS14 v4 reference. Verify initramfs content and command line statically. Keep the original OTA targets immutable.

Static validation does not demonstrate the bootloader will accept the artifact or that hardware works. Do not run a Fastboot boot command or write any image as a “test.” Any handset experiment is a distinct decision requiring exact image provenance, a confirmed procedure and a realistic recovery route.

## Current stopping point

The Windows workspace contains the verified OOS14.640 OTA reference set, prior source/build reports and this workflow. WSL access is currently denied, current tools/storage/source state cannot be rechecked, and the exact OnePlus config/build recipe is not established. Therefore the next action is read-only inventory after WSL access returns, followed by evidence collection for the missing build recipe—not a build.

## References

- [OnePlus kernel source repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895)
- [AOSP kernel build guide](https://source.android.com/docs/setup/build/building-kernels)
- [AOSP kernel build-system support](https://source.android.com/docs/setup/reference/bazel-support)
- [Linux kernel Kbuild with LLVM](https://docs.kernel.org/kbuild/llvm.html)
- [Linux kernel host tool requirements](https://docs.kernel.org/process/changes.html)
- [AOSP boot image format](https://source.android.com/docs/core/architecture/partitions/generic-boot)
- [AOSP vendor_boot format](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)
- [Offline inventory script](scripts/AURA_Phase3_OfflineInventory.sh)
