# Project AURA Phase 4 — Next Milestone Recommendation

**Date:** 8 December 2026

## What Phase 4 established

1. The CPH2411-family candidate DTBO entries are identified in the exact reconstructed OOS14 `.640` package. Entries 00, 04, and 08 each include project 21862; all their external-fixup names exist in the embedded MT6895 base DTB symbol table. Their active selection and the physical panel remain unknown.
2. The user's Phase 3 inventory completed in the existing Debian terminal. Debian 13.5/WSL2 reports 12 logical CPUs, 7.4 GiB visible RAM (6.9 GiB available), and 951 GiB virtual free space; Windows C: has 136.5 GiB physical free. The source checkout is clean at the `.500` commit, and the vendor module checkout retains 9,812 status entries.
3. The assistant-side WSL CLI still returns `Wsl/E_ACCESSDENIED`, but the user's shell can run read-only scripts and write logs. This is an assistant access limitation, not a demonstrated WSL distribution outage.
4. No valid exact OnePlus kernel build command can yet be given. The source branch is confirmed at OOS14 `.500`, while the phone baseline and OTA reference are `.640`; the config contents, compiler selection, external build dependencies, product DTB selection, and packaging path remain unresolved.

## Recommended next milestone

**Milestone:** Read the preserved kernel build metadata and board-DTB selection inputs from Debian without altering either checkout.

The command to run is:

```bash
bash "/mnt/c/AURA/research files/AURA_PHASE4_SourceBuildInspection.sh"
```

This script reads the kernel README, Android/build configs, DTB Makefile and relevant DTS files; it searches for external DTB build integration and nearby compilers. Its only write is a timestamped log under `C:\AURA\logs`. It does not query the phone, download, install, build, or edit either source checkout. The earlier Phase 3 inventory already ran; see its [log](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt). Preserve the incomplete vendor-module checkout exactly as-is.

## Earliest later technical milestone

After those inputs are proven, the earliest useful host-side engineering milestone is a **reproducible, isolated kernel-plus-board-DTB build from a provenance-matched CPH2411 source/config**, with logs and artifact hashes. This would validate the vendor build pipeline; it would not be a native Linux port and would not involve the handset. It requires a separate explicit build approval.

Native Linux boot remains a later and blocked milestone. The phone must remain locked on OOS14 `.640`; no unlock, root, flash, partition write, slot switch, unverified boot, hardware-control sysfs write, or recovery experiment is recommended or was performed. A boot attempt must wait for a separate decision after a verified artifact, exact LK/AVB path, hardware support and practical recovery route are established.

## Reports and evidence

- [WSL access diagnosis](AURA_PHASE4_WSL_ACCESS_DIAGNOSIS.md)
- [Host resource inventory](AURA_PHASE4_HOST_RESOURCE_INVENTORY.md)
- [Kernel source state](AURA_PHASE4_KERNEL_SOURCE_STATE.md)
- [DTB/DTBO mapping](AURA_PHASE4_CPH2411_DTB_DTBO_MAPPING.md)
- [OnePlus build recipe status](AURA_PHASE4_ONEPLUS_KERNEL_BUILD_RECIPE.md)
- [Bounded build feasibility](AURA_PHASE4_BOUNDED_KERNEL_BUILD_FEASIBILITY.md)
- [Read-only source inspection script](AURA_PHASE4_SourceBuildInspection.sh)
- [User-run Debian inventory log](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [Normalized host/WSL diagnostic log](../logs/AURA_Phase4_Host_WSL_Diagnostics_Normalized_20261208.txt)
- [PowerShell transcript](../logs/AURA_Phase4_Host_WSL_Diagnostics_20261208_190525.txt)
- [DTBO parser output](../logs/AURA_Phase4_DTBO_Parse_20261208_190453.txt)
