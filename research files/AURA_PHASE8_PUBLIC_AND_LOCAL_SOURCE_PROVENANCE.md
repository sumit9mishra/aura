# Project AURA Phase 8 - Public and Local Source Provenance

**Target:** OnePlus 10R India CPH2411 / OP5566L1, MediaTek MT6895, OxygenOS 14 `14.0.0.640(EX01)`  
**Research date:** 8 December 2026 (Asia/Kolkata)  
**Scope:** Read-only review of preserved project evidence and public repository/release pages. No code or source was downloaded, no Git remote was contacted, and no phone command was run.

## Finding

An exact CPH2411 OOS14 `.640` kernel source revision was **not identified** in the retained workspace or the public pages/search results inspected for this phase. No public source commit, tag, or manifest was found that ties the handset's `.640` build to a kernel tree revision, product configuration, toolchain, and DTB/DTBO selection.

The only locally proven target kernel source identity remains the clean, shallow CPH2411 OOS14 `.500` checkout at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, branch `oneplus/mt6895_u_14.0.0_10r`. Its commit subject identifies `.500`. The checkout has one visible grafted commit and no verified `.640` ref or delta. It cannot be reconciled to `.640` from available evidence.

This is a bounded negative finding, not proof that OnePlus never published a `.640` source snapshot. GitHub search indexing and the pages accessible in this review are not a complete audit of every historical ref or release archive.

## Local evidence

| Evidence | What it establishes | Limit |
|---|---|---|
| Saved read-only ADB baseline, `logs/OOS14_ADB_Baseline_20261208_134617.txt` | At capture, properties reported CPH2411, OP5566L1, MT6895, `CPH2411_14.0.0.640(EX01)`, Android 14, patch `2024-10-05`, slot `_b`, locked bootloader, green verified boot, and kernel `5.10.198-android12-9-o-gde711a41f199`. | Historical snapshot from 8 Dec 2026; no live query was made in Phase 8. Kernel version text is not a source revision. |
| `logs/OOS14_Phase2_BootImage_Verification_20261208.txt` | Offline OOS14 `.640` payload identity and reconstructed boot image metadata; exact image hashes and AVB structure are retained there. | Package self-consistency did not independently pin the embedded certificate to a separately obtained OnePlus trust anchor; not a source manifest or full-device restore set. |
| `research files/AURA_PHASE7_LOCAL_GIT_PROVENANCE_AND_REFS.md` | Local target repo branch/commit, shallow history, clean state, and absence of a locally verified `.640` ref/delta. | Does not establish upstream repository state outside this shallow checkout. |
| `research files/AURA_PHASE7_PRODUCT_BUILD_INPUT_DISCOVERY.md` | Bounded local search did not find CPH2411 product files, defconfig selection, `.640` manifest, or packaging inputs. | The conclusion is limited to paths and files inspected in the active WSL workspace. |

The separate incomplete vendor-module checkout remains preserved, including its recorded 9,812 status entries. It was not used to infer a release match and was not changed.

## Public repository and release evidence

| Source | Evidence class and visible identity | What it proves | What it does not prove |
|---|---|---|---|
| [OnePlusOSS MT6895 5.10 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) | Public repository owned by OnePlusOSS. The repository page currently shows default branch `oneplus/mt6895_s_12.1_oneplus_ace_race`. | OnePlusOSS maintains a public MT6895 Android kernel repository. | The displayed repository/default branch does not establish a CPH2411 `.640` revision. Direct inspection of the locally recorded `oneplus/mt6895_u_14.0.0_10r` branch page was unavailable in the web view; no remote ref was fetched. |
| [OnePlusOSS kernel_manifest](https://github.com/OnePlusOSS/kernel_manifest) | Public OnePlusOSS repository. The inspected page shows current default branch `oneplus/sm8650` and newer manifests. | OnePlusOSS has a public kernel-manifest repository. | The visible page did not expose a CPH2411/MT6895 `.640` pin. This limited page review is not a complete historical-manifest audit. |
| [OnePlus Community rollback thread](https://community.oneplus.com/thread/1733980920295194629) | Community thread lists the CPH2411 `14.0.0.640(EX01)` package and an `oxygenos.oneplus.com` OTA URL; it lists CPH2423 separately. | Identifies the target firmware package and regional model distinction. | It is firmware/rollback evidence, not kernel source provenance or a build recipe. |
| [Oneplus-10R LineageOS maintainer instructions](https://github.com/Oneplus-10R/releases) | Secondary maintainer material names CPH2411 and CPH2423 `.640` as firmware prerequisites and says an unlocked bootloader is required. It describes Android recovery/ROM image flashing. | Community Android ROM development exists for this device family and can use `.640` firmware. | It is not a native Linux port, does not pin the stock `.640` kernel source, and does not provide the exact stock product build manifest. No image was downloaded or recommended for use. |
| [Oneplus-10R maintainer release page](https://github.com/Oneplus-10R/releases/releases) | Public page shows an unofficial LineageOS release dated 27 Nov 2026. | Confirms community Android ROM release activity. | Does not prove native Linux support or stock kernel source correspondence. |

Exact-string public searches included `CPH2411_14.0.0.640`, `CPH2411 OOS14 640 kernel source`, `OP5566L1 14.0.0.640`, `OnePlus 10R 14.0.0.640 kernel`, `mt6895 21862 640`, `oneplus mt6895 u 14.0.0.640`, CPH2411 manifest/defconfig terms, and the local `.500` commit hash. These searches returned no exact `.640` source commit or manifest result. Search absence is not proof of nonexistence.

## Revision and delta assessment

| Question | Result |
|---|---|
| Is an exact public `.640` kernel revision explicitly identified? | **No, not in the evidence located.** |
| Is the candidate tied to the same official repository? | **No `.640` candidate was identified to compare.** The local `.500` repo origin is recorded as OnePlusOSS metadata, but Phase 8 did not contact that remote. |
| Is there a verified manifest pin, tag, or commit for `.640`? | **No.** |
| Is a `.500` to `.640` delta documented? | **No.** Whether code, config, modules, DTS/DTBO packaging, or only release metadata changed is unknown. |
| Can the `.500` checkout be treated as `.640` source because kernel version text matches a 5.10 family? | **No.** The installed kernel string and generic repository/device names do not establish source identity. |
| Is the correct `.640` source publicly identifiable but missing locally? | **Not established.** No exact candidate was identified publicly, so it cannot be described as a known missing revision. |

## Evidence classes and confidence

- **Local fact - high confidence:** captured ADB values, OTA reconstruction/image properties, and the local Git commit/state as recorded in the linked files.
- **Public primary-source fact - high confidence for page contents:** OnePlusOSS repository ownership/existence and the OnePlus Community firmware link. Neither gives the missing source pin.
- **Public secondary-source fact - medium confidence:** the maintainer's Android ROM requirements/release page. It proves Android ROM activity only to the extent stated on that page.
- **Inference - high confidence:** available evidence is insufficient to build a provenance-matched `.640` kernel or select product inputs.
- **Unknown:** whether another unindexed, private, archived, or otherwise uninspected OnePlus source release contains the exact `.640` mapping.

## Recommendation

Keep the `.500` checkout and incomplete vendor checkout unchanged. Do not claim `.640` source equivalence and do not start a build. The next evidence gate is a verifiable, already-held `.640` source/build manifest that pins the kernel commit, product config/defconfig, compiler, base DTB, project-21862 overlay and packaging rules. If no such local evidence exists, the source provenance remains an external blocker; locating it is a separate research step.

