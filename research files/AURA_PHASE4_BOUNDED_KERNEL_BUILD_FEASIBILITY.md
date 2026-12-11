# Project AURA Phase 4 — Bounded Kernel Build Feasibility

**Date:** 8 December 2026  
**Question:** Can the current laptop host a bounded CPH2411 kernel build?  
**Answer:** Plausible in principle; not currently build-ready and not demonstrated.

## Resource evidence

- Ryzen 5 5500U model string and 12 logical processors were observed from Windows-side sources; Debian `nproc` also reports 12. Six physical cores and 16 GB installed RAM are prior recorded values, not freshly verified: WMI calls returned access denied.
- The user-run Debian inventory saw 7.4 GiB total and 6.9 GiB available RAM, with 2 GiB swap unused. This is instantaneous and may reflect WSL limits.
- C: had about 136.5 GiB free. Debian `df -h /` reports 951 GiB available on `/dev/sdd`, which is virtual filesystem capacity and not additional physical disk space.
- Debian reports GCC 14.2, Make 4.4.1, and DTC 1.7.2; Clang, LLD, and GNU AArch64 cross-compiler are absent from PATH. The GCC build config exists but has not yet been read.
- Assistant-side WSL package version `3.0.5.0` and kernel `6.18.58.1-1` are readable, while assistant-side distro launch/status calls still fail with `Wsl/E_ACCESSDENIED`. The user-run inventory succeeded from VS Code Debian.
- Exact compiler, linker, source revision/status, configuration, output size, peak RAM and build duration are unknown. No benchmark exists.

## Feasibility by work type

| Work | Assessment |
|---|---|
| Static source and artifact inspection | Suitable once read access to the Debian checkout is restored |
| Bounded ARM64 vendor-kernel compilation | Likely feasible on this CPU class if the exact recipe is found, enough WSL disk is available, output is isolated, and job count is conservative; unproven today |
| Full Android platform build | Not assessed as a Phase 4 goal; the current evidence does not establish sufficient RAM/storage |
| Native Linux device build/boot | Not presently feasible as a validated result: board config/build path, Linux initramfs/rootfs, hardware drivers/firmware, and an allowed boot route are unresolved |

The source checkout is confirmed clean at `.500`, but the target remains `.640`. Unknown config/toolchain, missing exact DTB target, and absent recipe are stronger blockers than the CPU model. WSL filesystem capacity is visible, but its 951 GiB free figure cannot be consumed beyond physical C: free space; remeasure C: before any build.

## Build gate

The user-run read-only WSL inventory is complete. A build decision still requires source build-file inspection, exact vendor recipe/config/toolchain, exact DTB packaging target, and an output budget consistent with both WSL and host free space. Then create an output directory separate from the source trees, choose a conservative job limit based on live available RAM, and capture complete logs. A host-side build requires separate explicit approval; no build was authorized or attempted.

No credible time estimate can be given before a source/config/toolchain and a short authorized benchmark exist. No storage quota should be set from generic kernel-build estimates.

## Evidence

- [Normalized current host/WSL log](../logs/AURA_Phase4_Host_WSL_Diagnostics_Normalized_20261208.txt)
- [PowerShell transcript](../logs/AURA_Phase4_Host_WSL_Diagnostics_20261208_190525.txt)
- [User-run Debian inventory log](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [Read-only source inspection script](AURA_PHASE4_SourceBuildInspection.sh)
- [Phase 4 source-state assessment](AURA_PHASE4_KERNEL_SOURCE_STATE.md)
- [Phase 4 build-recipe status](AURA_PHASE4_ONEPLUS_KERNEL_BUILD_RECIPE.md)
- [Phase 3 laptop feasibility baseline](AURA_PHASE3_LAPTOP_BUILD_FEASIBILITY.md)
- [AOSP kernel build documentation](https://source.android.com/docs/setup/build/building-kernels)
