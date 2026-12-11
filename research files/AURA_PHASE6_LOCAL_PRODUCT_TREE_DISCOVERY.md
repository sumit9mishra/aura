# Project AURA Phase 6 — Local Product Tree Discovery

**Review date:** 8 December 2026  
**Scope:** Read-only discovery in the Windows-visible AURA workspace and review of retained Phase 4/5 evidence. Direct WSL filesystem access was denied in this session, so claims about the Linux home tree are limited to saved prior inspection records.

## Summary

No Android platform source tree, OnePlus/Oplus device tree, MediaTek product tree, vendor build tree, kernel checkout, or compiler prebuilts are present at the top level of the Windows-visible C:\AURA workspace. The previously recorded kernel checkout is under /home/sumit/AURA in Debian/WSL, but this Phase 6 session could not traverse that path: wsl.exe --list --verbose returned Wsl/E_ACCESSDENIED. No WSL repair or settings change was attempted.

The only local C:\AURA contents that resemble software source are AURA diagnostic/inventory scripts, a hardware matrix CSV, and Windows USB driver files. They do not provide Android product configuration or kernel build infrastructure.

## Observed local layout

C:\AURA contains Firmware, Firmware2, hardware, logs, Recovery, research files, scripts, and usb_driver. The following expected roots are absent from the Windows-visible workspace:

- C:\AURA\kernel
- C:\AURA\device
- C:\AURA\vendor
- C:\AURA\android
- C:\AURA\prebuilts

Observed content in scoped folders:

| Path | Observed content | Relevance |
|---|---|---|
| C:\AURA\hardware | matrix.csv | Hardware notes; not an Android DTS/product build tree. |
| C:\AURA\scripts | AURA_ADB_OOS14_Check.cmd, AURA_Linux_OOS14_Check.sh, AURA_Phase3_OfflineInventory.sh | Existing diagnostic/inventory utilities; none is an Android kernel build script. No script was executed in Phase 6. |
| C:\AURA\usb_driver | Android Windows USB driver INF/CAT/co-installer files and appthatismust.md | Host USB driver package, not a OnePlus Android product or Linux driver source tree. |
| C:\AURA\Firmware and Firmware2 | OTA payloads and payload_properties.txt | Firmware artifacts. Their metadata contains CPH2411 identifiers and oplus_separate_soft=21862; this does not supply source configuration. Archives/payloads were not unpacked. |
| C:\AURA\Recovery | Existing package metadata and OOS14_Phase2_20261208 extracted-image analysis folders | Contains preserved stock image evidence, not a source build tree. No images were modified. |

The bounded source-like-file search was limited to hardware, scripts, usb_driver, Firmware, Firmware2, and Recovery. It searched build/config extensions and the Phase 6 identifiers. Matches were limited to OTA properties identifying CPH2411/21862 and references inside AURA inventory scripts to the previously recorded kernel paths and expected files. No product makefile, device tree, defconfig, build wrapper, or toolchain was discovered in those Windows-visible roots.

## WSL and saved source evidence

- A read-only WSL distribution query returned Wsl/E_ACCESSDENIED in this session. Phase 6 did not attempt WSL repair, alter settings, or access the phone.
- The retained Phase 4 inspection log records the kernel source root as /home/sumit/AURA/kernel/oneplus-10r-u14 and captured its branch, commit, status count, Android.mk excerpts, MTK build config, DTS excerpts, and PATH tool availability. That is historical captured evidence; it is not a fresh Phase 6 traversal.
- The Phase 4 log reports no build/build.sh or build/build_abi.sh in the inspected kernel checkout and no product build_dtbimage.mk path in the searched AURA device/kernel roots.
- The prior source inspection did not establish a complete Android or MediaTek product tree elsewhere under /home/sumit/AURA. Phase 6 cannot strengthen that absence claim because direct WSL access failed.

## Conclusion

A complete Android/MediaTek product tree is **not found in the Windows-visible C:\AURA workspace**. Whether another local tree exists under the inaccessible WSL home is **unknown**. The saved evidence confirms a kernel-only source checkout exists in WSL but does not show that its product build dependencies are present.

## Evidence

- [Phase 6 bounded local inventory and search log](../logs/AURA_Phase6_LocalProductConfigDiscovery_20261208_2150.txt)
- [Phase 4 source/build inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 5 read-only evidence log](../logs/AURA_Phase5_ReadOnlyEvidence_20261208_204417.txt)
- [Phase 4 source state](AURA_PHASE4_KERNEL_SOURCE_STATE.md)
- [Phase 5 dependency map](AURA_PHASE5_BUILD_DEPENDENCY_MAP.md)
- [Phase 3 build-input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
