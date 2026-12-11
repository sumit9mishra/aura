# Project AURA Phase 6 — Kernel Source Provenance

**Review date:** 8 December 2026  
**Purpose:** Reconcile existing local source identity evidence with the CPH2411 OOS14 .640 target without changing or fetching repository data.

## Verified recorded source identity

The user-run Phase 4 inspection log records:

- Source root: /home/sumit/AURA/kernel/oneplus-10r-u14
- Branch: oneplus/mt6895_u_14.0.0_10r
- Commit: 6cb69107b8155aa2de3bbfc262a73d4fef61a5d4
- Commit subject: Synchronize code for OnePlus CPH2411_14.0.0.500(EX01), based on MTK release tag t-alps-release-s0.mp1.rc-V14.75
- Git status entry count at capture: 0

This verifies the identity and clean status as captured by the user-run inspection. It identifies a .500 source snapshot.

## Comparison to the target

Existing OOS14 .640 image records identify the kernel as 5.10.198-android12-9-o-gde711a41f199. The phone target remains .640. A matching Linux kernel version string establishes a kernel release label, not the source commit, patch set, configuration, compiler, or module ABI.

The reviewed project notes and Phase 5 evidence contain no verified .640 kernel source commit, tag, branch, manifest pin, build-provenance record, or documented .500-to-.640 source delta. No source fetch or network query was performed.

## Phase 6 limits and status

The current session could not directly inspect Git refs or other metadata in /home/sumit/AURA because read-only wsl.exe --list --verbose returned Wsl/E_ACCESSDENIED. The Phase 4 captured log is therefore the latest direct repository identity evidence available here. C:\AURA has no Windows-visible kernel checkout or .git repository at its root.

| Provenance item | Status | Basis |
|---|---|---|
| Recorded branch and commit | **VERIFIED from prior captured inspection** | Phase 4 source inspection log |
| Checkout clean at recorded capture | **VERIFIED from prior captured inspection** | status_entry_count=0 |
| Source release named by commit | **VERIFIED as .500** | Commit subject |
| Source commit matches OOS14 .640 | **UNKNOWN / not demonstrated** | No .640 source pin or source delta in reviewed local notes |
| Local Git tags/refs that identify .640 | **UNKNOWN** | Could not query WSL repository metadata in Phase 6 |
| Matching kernel release string proves commit identity | **NO** | Release string is not a source hash or provenance record |
| Repository content changed during Phase 6 | **NO** | No repository write or Git state-changing command was run |

## Conclusion

Treat the preserved source as a clean, recorded CPH2411 OOS14 .500 snapshot only. Do not describe it as a .640-matched tree. The established OOS14 .640 phone baseline is unchanged. A read-only query of the existing repository refs and local release/manifests is still needed to determine whether any .640 provenance is already present locally.

## Evidence

- [Phase 4 source/build inspection log](../logs/AURA_Phase4_SourceBuildInspection_20261208T150512Z.txt)
- [Phase 5 read-only evidence log](../logs/AURA_Phase5_ReadOnlyEvidence_20261208_204417.txt)
- [Phase 6 bounded local inventory and search log](../logs/AURA_Phase6_LocalProductConfigDiscovery_20261208_2150.txt)
- [Phase 3 kernel source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Phase 4 kernel source state](AURA_PHASE4_KERNEL_SOURCE_STATE.md)
- [OOS14 .640 boot-image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
