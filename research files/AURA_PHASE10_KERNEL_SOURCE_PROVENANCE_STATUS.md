# Project AURA Phase 10 — Kernel Source Provenance Status

**Inspection date:** 9 December 2026  
**Scope:** Read-only inspection of existing Debian-side source checkouts and their local Git metadata. No source repair, checkout, fetch, build, or Git configuration change was performed.

## Current checkout identities

| Linux path | Branch | HEAD | Working-tree status | Assessment |
|---|---|---|---|---|
| `/home/sumit/AURA/kernel/oneplus-10r-u14` | `oneplus/mt6895_u_14.0.0_10r` | `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4` — “Synchronize code for OnePlus CPH2411_14.0.0.500(EX01)…” | 0 status entries | Clean local CPH2411 `.500` snapshot; it is not evidence of `.640` source provenance. Preserve unchanged. |
| `/home/sumit/AURA/kernel/oneplus-vendor-mtk-u14` | `oneplus/mt6895_u_14.0.0_10r` | `13ad47ca8d7340a4f41abe8a62c962c33f62739d` | 9,812 status entries; no untracked entries | Incomplete/highly dirty vendor source checkout. Preserve exactly as found; do not reset, clean, checkout, or repair. |
| `/home/sumit/AURA/kernel/oneplus-mt6895` | `oneplus/mt6895_s_12.1_oneplus_ace_race` | `627e10bcc7a36ce80ca9ac834fde02153f73571d` — “Synchronize codes for oneplus_ace_race ColorOS 12.1.0…” | 0 status entries | Separate Ace Race / older software branch. It does not establish CPH2411 `.640` compatibility. |

The complete captured local branch, commit, status counts, and targeted tracked-path search are in the [Phase 10 Debian evidence log](../logs/AURA_Phase10_DebianArtifactInventory_20261209_1054.txt). Earlier source/build conclusions are in the [Phase 7 product configuration report](AURA_PHASE7_PRODUCT_CONFIG_AND_BUILD_INPUTS.md) and [Phase 8 manifest status report](AURA_PHASE8_CPH2411_OOS14_640_MANIFEST_STATUS.md).

## What the source search establishes

- The `.500` CPH2411 source tree contains generic MT6895 build/configuration references and broad matches for Android/MediaTek build inputs. A targeted tracked-path search returned 97 broad matches, but did not identify a selected CPH2411 project 21862 / `.640` product input, exact `.640` defconfig/overlay selection, or release-pinned packaging manifest.
- Generic MT6895 configuration files and DTS references are not sufficient to select the correct CPH2411 board, display/touch variant, DTB, or DTBO for the `.640` firmware.
- Phase 7 inspection found no complete product tree/manifest, selected defconfig, complete build wrappers or packaging makefiles, exact `.640` source, or reproducible toolchain pins. The captured environment lacked Clang/LLD/LLVM and AArch64/ARM32 cross tools on `PATH`; GCC 14.2 alone did not satisfy the recorded LLVM build declaration.
- The checkout identities do not prove source completeness or successful buildability. No build was attempted.

## Remote metadata discrepancy

Phase 10 `git remote -v` output was empty for all three paths. Phase 7 notes record an `origin` URL for the clean `.500` tree (`https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895.git`) and local origin-named refs. The observed difference is unresolved. No remote was contacted and no Git config was changed; the reason could be a changed local configuration or a difference in how earlier metadata was captured, but neither explanation is established.

## Confirmed facts, interpretation, and unknowns

**Confirmed:** the three local checkout identities and status counts above; the `.500` tree is clean; the vendor tree has 9,812 status entries and no untracked files; the Ace Race tree is clean; no remote is configured in the Phase 10 `git remote -v` output.

**Evidence-supported interpretation:** the current local material does not establish an exact source-to-binary link from the `.640` OTA to a kernel source commit and selected build inputs. The `.500` CPH2411 source tree may be useful for comparative inspection, but cannot be treated as `.640` source without the missing provenance.

**Unknown:** whether OnePlus published or privately supplied an exact `.640` source release; whether the dirty vendor checkout has locally recoverable intended content; why the remote metadata differs from Phase 7; and which precise project-specific DTB/DTBO and packaging inputs produced the installed `.640` build.

## Safe next gate

Locate an already-held `.640` source/build manifest that ties the source revision, CPH2411 product configuration, toolchain, kernel build inputs, modules, base DTB, and DTBO selection/packaging to the verified stock artifacts. Until that evidence exists, keep all three checkouts unchanged and do not build, package, or boot a custom image.
