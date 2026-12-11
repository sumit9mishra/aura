# CPH2411 Custom Android ROM Compatibility

**Checked:** 8 December 2026  
**Scope:** Source/document review only. No ROM, recovery or image was downloaded or installed.

## Finding

A credible **unofficial Android** candidate explicitly names both CPH2411 and the user's OOS14 `.640` baseline: the Oneplus-10R maintainer repository's unofficial LineageOS release. The README requires `CPH2411_14.0.0.640(EX01)` or `CPH2423_14.0.0.640(EX01)` firmware and an unlocked bootloader. The release page shows an item titled ?Lineage Os 28 November Unofficial,? tag `v1.0`, released 27 November 2026 and marked Latest on the review date. This is a current community candidate, not OnePlus support and not official LineageOS device support. Its existence does not establish native Linux support.

Confidence: **moderate** that a CPH2411 Android ROM route exists for the `.640` base, because the maintainer says so explicitly and supplies image assets; **not verified** on this individual handset or from a per-asset compatibility manifest.

## Best-supported candidate

| Item | Maintainer evidence | Assessment |
|---|---|---|
| Project | [Oneplus-10R/releases](https://github.com/Oneplus-10R/releases), unofficial LineageOS for the shared `pickle` family | Community project; not official LineageOS support |
| Exact supported baselines | README explicitly lists `CPH2423_14.0.0.640(EX01)` **or** `CPH2411_14.0.0.640(EX01)` | Exact current CPH2411 firmware matches the published prerequisite |
| Unlock | README says unlocked bootloader and to use `fastboot flashing unlock`; USB debugging required | Maintainer procedure corroborates the community unlock path, not official OnePlus model confirmation |
| Files | Latest LineageOS zip plus `boot.img`, `dtbo.img` and `vendor_boot.img` for `pickle` | Release page says six assets, but browser-rendered asset names/hashes were unavailable; no files downloaded |
| Documented install path | `fastboot flash --slot=all` for `boot`, `dtbo`, and `vendor_boot`; reboot to recovery; factory reset; `adb sideload` the ROM zip | Explicitly writes both slots for those image partitions and wipes data; not a temporary boot procedure and not performed |
| Release activity | Latest page showed tag `v1.0`, released 27 Nov 2026, ?Initial Release,? marked Latest | Fresh as of 8 Dec, but one release does not establish a sustained maintenance record |

The README's FAQ is ambiguous: it says CPH2423's latest firmware is included in the ROM zip but does not clearly guarantee that CPH2411 firmware is bundled or updated the same way. Before a future separate decision, a maintainer should confirm the exact CPH2411 asset/build, firmware included or expected, current CPH2411 test result, and recovery package. The current browser view did not expose asset hashes or complete asset names, so they remain unknown.

The maintainer says its build uses its own signing keys and makes a Play Integrity claim that may stop working. The README also says requests concerning Google apps, OnePlus Camera and Play Integrity may be ignored. These are maintainer statements, not independent test results. They are relevant to Android compatibility and are not evidence of OEM signing or Linux support.

## Other community material

- The [XDA shared unofficial LineageOS 10R/Ace thread](https://xdaforums.com/t/shared-lineageos-unofficial-10r-ace.4718351/) and the maintainer's [device tree](https://github.com/Oneplus-10R/device_oneplus_pickle) are useful development references. The XDA page did not expose the current first-post compatibility matrix in this review.
- The [older SourceForge LineageOS folder](https://sourceforge.net/projects/oneplus-10r/files/LineageOs/) and [crDroid folder](https://sourceforge.net/projects/oneplus-10r/files/Crdroid/) contain 2024-era material. They demonstrate earlier Android porting work but should not be treated as current `.640` install guidance.
- CPH2411 is the Indian 150 W model; CPH2423 is a distinct Indian 80 W model and PGKM10 is the China OnePlus Ace. Shared `pickle` naming does not make their boot images interchangeable. The latest maintainer README explicitly names CPH2411 and CPH2423 firmware but does not name PGKM10 in the requirements reviewed.

## Relevance to AURA

This is Android ROM development. Its boot, vendor_boot, DTBO and system package continue to depend on Android boot semantics, Android vendor interfaces and device firmware. It proves neither a mainline CPH2411 device tree nor Linux drivers, Linux initramfs compatibility, `fastboot boot`, or a path to run AURA's native Linux OS. For the native Linux project it is useful evidence about image packaging and a potential later stock/Android recovery reference only.

## Decision

Treat this ROM as a credible research lead and compatibility signal?not an approved installation plan. It requires an unlock, partition writes, recovery and factory reset. Those actions are outside this phase. Keep using the official OOS14 `.640` locked baseline until a separate decision is made and recovery readiness is independently established.

## Sources

- [Maintainer README and requirements/install steps](https://github.com/Oneplus-10R/releases)
- [Maintainer releases](https://github.com/Oneplus-10R/releases/releases)
- [Maintainer device tree](https://github.com/Oneplus-10R/device_oneplus_pickle)
- [XDA development thread](https://xdaforums.com/t/shared-lineageos-unofficial-10r-ace.4718351/)
- [Archived SourceForge builds](https://sourceforge.net/projects/oneplus-10r/files/LineageOs/)
- [OnePlus 10R India specifications](https://www.oneplus.in/10r/specs)
- Local `.640` reconciliation: [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md).
