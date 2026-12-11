# Project AURA Phase 7 — Active WSL Session Inventory

**Review date:** 8 December 2026  
**Target:** OnePlus 10R India CPH2411 / MT6895; handset baseline remains locked OxygenOS 14 `.640`.  
**Method:** Read-only commands in the already-open Debian terminal in VS Code. No separate WSL launch, WSL setting change, device command, build, install, download, source write, or Git state change was performed.

## Result

The already-open terminal is an accessible Debian 13.5 session under WSL2, currently at `/home/sumit/AURA`. Both the Linux source tree and the Windows-mounted project tree are accessible. They are **separate and complementary trees**, not duplicate views of one directory.

## Observed session

The evidence log records:

- `pwd`: `/home/sumit/AURA`
- User: `sumit`, UID/GID 1000
- Kernel: `6.18.58.1-microsoft-standard-WSL2`, x86_64
- Distribution: Debian GNU/Linux 13 (trixie), reported Debian version 13.5
- WSL environment: `WSL_DISTRO_NAME=Debian`; `WSL_INTEROP=/run/WSL/14150_interop`
- 12 logical CPUs, 7.4 GiB visible memory, 2 GiB swap
- Root filesystem: ext4, approximately 951 GiB free as visible to WSL
- Windows C: mount: `/mnt/c`, filesystem type 9p/DrvFS; approximately 136 GiB free at capture

These are a point-in-time environment snapshot, not a promise of physical storage or host capacity. The large WSL virtual-disk free-space figure is not additional physical disk capacity.

## Project path comparison

| Path | Observed state | Interpretation |
|---|---|---|
| `/home/sumit/AURA` | ext4 directory on WSL root filesystem; contains `kernel`, `device-tree`, `rootfs`, `Recovery`, `firmware`, `patches`, `tools`, and Linux-side logs | Existing Linux source/development tree |
| `/mnt/c/AURA` | C: mounted through 9p/DrvFS; contains `Firmware`, `Firmware2`, `hardware`, `Recovery`, `research files`, `scripts`, `usb_driver`, and Windows-side logs | Windows-visible project records, firmware, and research tree |

The mount/device/inode metadata distinguishes the two roots. The Linux tree has three kernel Git checkouts, while the Windows tree has no `kernel` directory. Conversely, `research files/context.md`, the Phase 4 source inspection script, and its log exist under `/mnt/c/AURA` but were reported missing at their corresponding paths under `/home/sumit/AURA`. The context file hash observed by the WSL inventory was `8f1915bcdb57d1f3650864461caeae0f0eea44a12036f008478cdccc433c7b03` (84,513 bytes before this Phase 7 append).

**Working-path conclusion:** Keep existing kernel/source repositories in `/home/sumit/AURA`; keep project reports, logs, and Windows-managed firmware artifacts in `C:\AURA` (visible in Debian as `/mnt/c/AURA`). Do not copy or mirror the trees based on this inventory.

## Build inputs and access limits

The bounded file-path search found two kernel integration trees and their `Android.mk`, `kenv.mk`, `scripts/gen_build_config.py`, and `kernel/configs/ext_modules.list`. It did not establish an Android platform source tree, product/device tree, product makefiles, named CPH2411 defconfig, DTB/DTBO packaging makefiles, or the referenced kernel build wrappers. Detailed results and the search exclusions are in the evidence log and product-input report.

The earlier `Wsl/E_ACCESSDENIED` arose from the assistant-side Windows WSL-management/launch path recorded in previous phases. In Phase 7, the user's already-open Debian shell operated successfully. No WSL repair, service restart, setting change, or separate session launch was attempted.

## Evidence

- [Phase 7 active WSL evidence log](../logs/AURA_Phase7_ActiveWSL_20261208_163954.txt)
- [Phase 6 local product-tree report](AURA_PHASE6_LOCAL_PRODUCT_TREE_DISCOVERY.md)
- [Phase 4 WSL access diagnosis](AURA_PHASE4_WSL_ACCESS_DIAGNOSIS.md)
- [Phase 3 offline inventory](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)

