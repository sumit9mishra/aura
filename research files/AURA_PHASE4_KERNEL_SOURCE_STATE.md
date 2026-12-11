# Project AURA Phase 4 — Kernel Source State

**Date:** 8 December 2026  
**Target:** OnePlus 10R India CPH2411 / MT6895, OOS14 `.640`.  
**Method:** Current Windows workspace plus the user's successful read-only Debian inventory. No Git checkout was repaired, reset, cleaned, or changed.

## Current state and confidence

| Item | Last recorded evidence | Phase 4 status |
|---|---|---|
| Manufacturer source | [OnePlusOSS MT6895 5.10 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) | Repository identity is high confidence; branch contents were not live-queried this turn |
| Branch | `oneplus/mt6895_u_14.0.0_10r` | Confirmed by the user-run read-only inventory |
| Commit | `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, subject identifies `CPH2411_14.0.0.500(EX01)` | Confirmed by the user-run inventory |
| Kernel checkout status | 0 Git status entries | Clean at inventory time |
| Phone/OTA kernel | OOS14 `.640`, kernel string `5.10.198-android12-9-o-gde711a41f199` | Verified in retained OOS14 records; same version family/string does not establish source identity |
| `.640` source alignment | No `.640` source commit or verified `.500`→`.640` source diff recorded | Unknown / missing |
| Kernel checkout build files | `Android.mk`, `build.config.mtk.aarch64`, and `.gcc` variant exist; standalone `build/build.sh`, `build/build_abi.sh`, root `.config`, and `arch/arm64/configs/mt6895_defconfig` are absent | Confirmed by user-run inventory |
| Board DTS files | `oplus6895_21861.dts`, `oplus6895_21863.dts`, and `oplus6895_21861_T0.dts` exist | Confirmed by user-run inventory; content/build selection not yet re-read |
| Config filename search | No matching `*6895*`, `*oplus*`, `*pickle*`, `*mtk*`, or `*mediatek*` entries returned from `arch/arm64/configs` | Filename search only; no config content conclusion |
| Product build environment | Prior inspection found Android/MediaTek files referenced outside the checkout, including `device/mediatek/build/core/build_dtbimage.mk` | External dependency path and supported invocation unresolved |
| CPH2411 config and DTB target | No verified product config, defconfig, selected DTB target, or packaging recipe | Missing / unknown |
| Related vendor modules | Commit `13ad47ca8d7340a4f41abe8a62c962c33f62739d`; inventory reports 9,812 existing status entries | Preserve exactly; do not reset, restore, clean, repair, or build |

The Debian inventory reports Debian 13.5, 12 logical CPUs, 7.4 GiB total RAM visible to WSL, 6.9 GiB available, and 951 GiB available in the virtual `/` filesystem. PATH has GCC 14.2 and DTC 1.7.2 but no Clang/LLD or GNU AArch64 cross-compiler. The `.gcc` build config exists, but its contents and any bundled/external compiler path have not yet been inspected, so the required compiler remains unknown.

The Debian inventory reports Debian 13.5, 12 logical CPUs, 7.4 GiB total RAM visible to WSL, 6.9 GiB available, and 951 GiB available in the virtual `/` filesystem. PATH has GCC 14.2 and DTC 1.7.2 but no Clang/LLD or GNU AArch64 cross-compiler. The `.gcc` build config exists, but its contents and any bundled/external compiler path have not yet been inspected, so the required compiler remains unknown.

## Completeness and buildability

**A reproducible CPH2411 `.640` kernel build is not established.** This is not a failed build: no kernel compilation was attempted. The user-run inventory confirms the checkout is clean at the `.500` commit, but that does not prove correspondence to the current `.640` binaries. The absent standalone build scripts and named defconfig, unresolved product configuration, unverified compiler selection, external MediaTek/Android build files, and unknown DTB packaging path prevent a trustworthy command from being specified. The inventory confirms file presence and status; it did not read build-file contents.

AOSP's generic guidance says Android 13 introduced Kleaf/Bazel and that its generic `build/build.sh` workflow is unsupported for Android 14 and later. That is a rule for AOSP common-kernel branches, not evidence that this vendor 5.10 fork uses Kleaf. The exact OnePlus branch's supported build entry point must be read from its own scripts/configuration after source access is restored. Do not substitute a generic `make defconfig` or AOSP command.

## Preservation rules

- Keep the incomplete vendor-module checkout untouched; do not reset, restore, clean, repair, or build inside it.
- Do not alter either source checkout during inventory. A later build, if approved, must use a separate output directory and verified inputs.
- Do not fetch a newer branch or source archive as part of this phase; source provenance and `.640` alignment must be established first.
- No device command, boot attempt, unlock, flash, or partition change was made.

## Next evidence needed

The user-run inventory script has completed. Next, run [the Phase 4 read-only source inspection script](AURA_PHASE4_SourceBuildInspection.sh) from the already-open Debian terminal. It captures the branch README/build configs, DTS Makefile and board DTS headers, plus searches for external build integration and nearby toolchains; it writes only a dated log under `C:\AURA\logs`. It has not been run yet. This evidence will determine whether the GCC config leads to an exact host recipe or whether required inputs remain external.

## References

- [OnePlusOSS MT6895 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895)
- [Recorded Android 14 10R branch](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895/tree/oneplus/mt6895_u_14.0.0_10r)
- [AOSP kernel build documentation](https://source.android.com/docs/setup/build/building-kernels)
- [AOSP branch/build-system compatibility](https://source.android.com/docs/setup/reference/bazel-support)
- [Phase 3 source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Phase 3 build-input gaps](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [User-run Phase 3 inventory evidence](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [User-run Phase 3 inventory evidence](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
