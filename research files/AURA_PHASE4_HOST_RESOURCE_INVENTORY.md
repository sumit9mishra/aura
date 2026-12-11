# Project AURA Phase 4 — Host Resource Inventory

**Date:** 8 December 2026 (Asia/Kolkata)  
**Purpose:** Determine whether this laptop can support a bounded kernel-only build after the source recipe is established. No build or resource-consuming operation was run.

## Current Windows-side measurements

| Resource | Current observation | Evidence quality |
|---|---:|---|
| CPU model | AMD Ryzen 5 5500U with Radeon Graphics | Read from Windows processor registry; high confidence for model string |
| Logical processors | 12 in both Windows environment and Debian `nproc` | Current inventory; high confidence for logical count |
| Physical cores | Not freshly verified; prior project notes record 6 | Prior record only; WMI query was denied |
| Debian-visible RAM | 7.4 GiB total, 6.9 GiB available at 14:09 UTC; 2 GiB swap, unused | User-run Debian inventory; instantaneous and may reflect WSL limits |
| Windows available RAM | 5,648 MB at 19:05 local | Earlier `Get-Counter` snapshot; varies with workload |
| Installed RAM | Not freshly verified; prior project notes record 16 GB | Prior record only; WMI query was denied |
| C: capacity | 510,912,360,448 bytes (about 475.8 GiB) | Current `DriveInfo` read |
| C: free | 146,553,610,240 bytes (about 136.5 GiB); Debian `/mnt/c` reports 136 GiB | Windows read and user-run Debian inventory |
| Debian `/` filesystem | `/dev/sdd`, 1007 GiB total, 5.4 GiB used, 951 GiB available | User-run `df -h /`; virtual capacity, not additional physical C: space |
| OS/version values | `wsl --version`: Windows `10.0.26300.9974`; registry: `Windows 10 Home Single Language`, `26H2`, build `26300`, UBR `9974` | Raw values retained; product-name/branch mismatch is not interpreted |

The user-run log confirms Debian 13.5 (Trixie), x86-64, under WSL2 with kernel `6.18.58.1-microsoft-standard-WSL2`. The assistant-side service query reports WslService Running and WSL package `3.0.5.0`, kernel `6.18.58.1-1`. The apparent 951 GiB available inside `/` must not be treated as physical free space: Windows C: has about 136.5 GiB free, which is the host allocation limit if the WSL virtual disk resides there.

Debian PATH tools present: GCC 14.2, GNU Make 4.4.1, Git 2.47.3, Python 3.13.5, DTC 1.7.2, `bc`, `bison`, `flex`, `pahole`, OpenSSL, `rsync`, `cpio`, `unzip`, `xz`, and `zstd`. Missing from PATH: Clang, `ld.lld`, `aarch64-linux-gnu-gcc`, `mkbootimg`, `unpack_bootimg.py`, and `avbtool`. A compiler bundled elsewhere in a source/dependency tree has not been ruled out.

## Feasibility assessment

The CPU class and 12 logical processors are suitable in principle for ARM64 cross-compilation. Debian reported about 6.9 GiB available RAM during the user-run inventory. A bounded kernel build may be possible with controlled parallelism, but **current build readiness is not established**. WSL reports large virtual free capacity while C: has about 136.5 GiB physically free; required output size and virtual-disk growth are unknown. There is no defensible build-time estimate until the OnePlus recipe, compiler, and build behavior are known.

The project’s previous 16 GB RAM / six-core figures remain historical. The new measurements do not supersede them with fresh total-memory or physical-core values. C: free space is not a substitute for WSL free space: the source and build output are under the Debian filesystem.

**Decision:** Host hardware is plausible for a later, bounded kernel-only build; the current session is not build-ready. Do not build until WSL inventory, exact branch recipe/config/toolchain, source integrity, DTB target, output location, storage budget, and user approval are in place. A full Android platform build is outside this Phase 4 scope.

## Diagnostic log and references

- [Normalized current host/WSL diagnostic log](../logs/AURA_Phase4_Host_WSL_Diagnostics_Normalized_20261208.txt)
- [PowerShell transcript](../logs/AURA_Phase4_Host_WSL_Diagnostics_20261208_190525.txt)
- [User-run Debian inventory log](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [Read-only build-input inspection script](AURA_PHASE4_SourceBuildInspection.sh)
- [Phase 3 laptop feasibility baseline](AURA_PHASE3_LAPTOP_BUILD_FEASIBILITY.md)
- [AOSP kernel build documentation](https://source.android.com/docs/setup/build/building-kernels)
- [WSL filesystem guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems)
