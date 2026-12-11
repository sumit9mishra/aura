# Project AURA Phase 7 — Local Git Provenance and Refs

**Review date:** 8 December 2026  
**Method:** Local, read-only Git metadata queries from the active Debian session. No network access, fetch, ref update, branch change, or repository repair was performed.

## CPH2411 OOS14 kernel checkout

Path: `/home/sumit/AURA/kernel/oneplus-10r-u14`  
Recorded origin metadata: `https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895.git`  
Branch: `oneplus/mt6895_u_14.0.0_10r`  
HEAD: `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`  
Subject: `Synchronize code for OnePlus CPH2411_14.0.0.500(EX01) Based on MTK release TAG:t-alps-release-s0.mp1.rc-V14.75`  
Commit date: 20 March 2024  
Working tree: clean; `git status --short` returned no entries.

### Local ref and history results

- Local branch and `origin/` tracking branch both point to the recorded OOS14 `.500` commit.
- No local tags were listed.
- No ref name or commit subject identifying `.640` was found in the captured bounded local queries.
- The bounded recent history contains one grafted commit; the reflog shows the initial clone. This is a shallow/incomplete history view, not a complete upstream history audit.
- No local `.500`→`.640` source delta, `.640` source pin, or matching device source manifest was found.

**Confirmed:** the checkout currently preserves a clean `.500`-identified source snapshot.  
**Not established:** whether OnePlus published other `.640` source refs elsewhere, whether this `.500` tree shares code with `.640`, or what exact source produced the handset's running kernel. The configured origin is local Git metadata only; it was not contacted or independently checked during this phase.

## Other local repositories

| Path | Local identity | Status | Relevance |
|---|---|---|---|
| `/home/sumit/AURA/kernel/oneplus-mt6895` | Branch `oneplus/mt6895_s_12.1_oneplus_ace_race`; commit `627e10bcc7a36ce80ca9ac834fde02153f73571d`; subject identifies OnePlus Ace Race ColorOS 12.1; 24 June 2022 | Clean | MT6895 comparison material, but different device/software release; not evidence of a CPH2411 `.640` build |
| `/home/sumit/AURA/kernel/oneplus-vendor-mtk-u14` | Branch `oneplus/mt6895_u_14.0.0_10r`; commit `13ad47ca8d7340a4f41abe8a62c962c33f62739d`; OnePlus MTK kernel-module release metadata | 9,812 status entries | Preserve exactly. It was inspected only for metadata/status; it was not repaired, cleaned, built, or used as a build input |

The OOS14 kernel and vendor-module repository origins are recorded as OnePlusOSS repositories in their local metadata. No remote query was made.

## Provenance decision

The only locally proven target kernel source identity is the clean OOS14 `.500` commit above. The local clone has no `.640` ref and exposes only a one-commit grafted history, so it cannot prove a `.640` relationship or rule out a `.640` source release outside this local clone. The Ace Race repository is not a substitute for the CPH2411 product configuration. The incomplete vendor checkout remains off-limits for repair or compilation.

## Evidence

- [Phase 7 active WSL evidence log](../logs/AURA_Phase7_ActiveWSL_20261208_163954.txt)
- [Phase 5 exact kernel build assessment](AURA_PHASE5_EXACT_KERNEL_BUILD_RECIPE.md)
- [Phase 6 kernel source provenance report](AURA_PHASE6_KERNEL_SOURCE_PROVENANCE.md)
- [Recorded OnePlusOSS kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) — origin recorded locally; not accessed during this phase.

