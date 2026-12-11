# Project AURA Phase 8 - CPH2411 OOS14 `.640` Manifest Status

**Target:** CPH2411 / OP5566L1, project code 21862, MT6895  
**Baseline:** OxygenOS 14 `CPH2411_14.0.0.640(EX01)`  
**Status date:** 8 December 2026 (Asia/Kolkata)

## Executive result

No complete public or local manifest was found that connects this exact firmware build to the kernel source revision, CPH2411 product configuration, defconfig/overlays, compiler/linker, base DTS/DTB, DTBO selection, module inputs, and packaging scripts. Existing evidence verifies firmware identity and some image structure, but firmware metadata is not a kernel source pin.

## Target identity evidence

### Saved live-device properties

The read-only ADB snapshot at `logs/OOS14_ADB_Baseline_20261208_134617.txt` records:

- Model `CPH2411`; device/product `OP5566L1`
- Board/platform/hardware `mt6895`
- Full display build `CPH2411_14.0.0.640(EX01)`
- Android release 14; SDK 34
- Security patch `2024-10-05`; incremental `S.1a4ae50_1-37461`
- Kernel string `5.10.198-android12-9-o-gde711a41f199`
- Active slot `_b`; `ro.boot.flash.locked=1`; vbmeta state `locked`; verified boot state `green`

These are values captured from the device on 8 Dec 2026. Phase 8 did not query the phone. The kernel string alone does not reveal the source commit or config.

### OTA and extracted-image evidence

The Phase 2 offline verification log records `C:\AURA\Recovery\payload.bin`, 6,481,355,148 bytes, SHA-256 `547139502CCEF49F77160DC23314CCE2B1B37AB5353F70BB6CCD3B0458DFA6E8`. The payload `FILE_HASH` property matched the file. Its metadata identifies `version_name=CPH2411_14.0.0.640(EX01)`, `pre-device=OP5566L1`, post-build `OnePlus/CPH2411/OP5566L1:14/UKQ1.230924.001/S.1a4ae50_1-37461:user/release-keys`, and standard security patch `2024-10-05`.

The same metadata includes inconsistent auxiliary values (`ota_target_version=CPH2411_11.A.88_8880_202209231035` and `security_patch=2088-04-05`). The prior verification correctly treated these as inconsistent auxiliary fields, not the installed build identity. Signature verification was internally self-consistent using the OTA's embedded certificate; an independent trust-anchor pin was not recorded.

Extracted OOS14 `.640` images in `logs/OOS14_Phase2_BootImage_Verification_20261208.txt` include boot v4 with the kernel string above, vendor_boot v4 with one generic MT6895 DTB table entry, and a 19-entry DTBO image. Those structures do not encode an identified source commit or complete product build manifest. Current `Firmware` and `Firmware2` `payload_properties.txt` files are OOS15 metadata; they are not the `.640` payload and were not used to identify the handset baseline.

## Manifest field assessment

| Required manifest field | Status | Evidence and remaining gap |
|---|---|---|
| Device model | **VERIFIED** | Saved device properties and OTA metadata identify CPH2411. |
| Regional/product variant | **VERIFIED** | OP5566L1 in device properties and OTA metadata. CPH2423 is a separate Indian model listed separately by the community firmware thread. |
| OOS full build | **VERIFIED** | Device snapshot and OTA version name identify `CPH2411_14.0.0.640(EX01)`. |
| Android version / patch | **VERIFIED** | Android 14 and `2024-10-05` in saved device properties and normal OTA target metadata. |
| MT6895 platform | **VERIFIED** | Device property and extracted generic vendor DTB identify MT6895. |
| Kernel version string | **VERIFIED** | `5.10.198-android12-9-o-gde711a41f199` in the device snapshot and boot image. It is not a source revision. |
| OTA payload identity/hash | **VERIFIED** | Existing reconstructed payload record gives payload size and SHA-256; package signature caveat is retained above. |
| Kernel repository | **PARTIALLY VERIFIED** | Local checkout is OnePlusOSS MT6895 Android 5.10 source. Exact `.640` source pin is missing; Phase 8 did not fetch a remote. |
| Kernel branch/commit/tag for `.640` | **MISSING** | Only local target commit is `.500`, `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`. |
| `.500` to `.640` source delta | **UNKNOWN** | No source diff or release mapping found. |
| CPH2411/OP5566L1 product makefile / board config | **MISSING** | Not found in bounded local workspace searches or public exact-string searches. |
| Kernel defconfig and config overlays | **MISSING** | No CPH2411/project-21862 product-selected defconfig/overlay values found. |
| Exact compiler/linker version | **MISSING** | Local kernel build config declares LLVM mode, but no exact Clang/LLD version is established. |
| Android/MediaTek/Oplus platform revision | **UNKNOWN** | Integration makefile references product/platform inputs; no `.640` platform manifest was found. |
| Base DTS / DTB image name / product selection | **MISSING** | Extracted vendor_boot DTB is generic MT6895 and has one table entry; no CPH2411 product selection is mapped. |
| DTBO project/panel candidate | **PARTIALLY VERIFIED** | Project-21862 candidates are present in stock DTBO; active entry and physical panel/touch pair are unknown. |
| Module build inputs / ABI pin | **MISSING** | No manifest pins matching `.640` module sources/config/ABI inputs. The incomplete module checkout is not a substitute. |
| Packaging scripts and output image parameters | **MISSING** | Android.mk integration helpers exist locally, but referenced platform/MediaTek packaging makefiles and product values are not established. |

## What firmware evidence can and cannot establish

Firmware metadata establishes the model, build, platform family, project code, and target images to the extent recorded by the existing offline checks. It does **not** establish which public Git revision generated the kernel, the exact config used, the product-selected DTS/DTBO candidate, or a reproducible toolchain/packaging command. The `21862` project value and matching DTBO candidate support a project association, not an end-to-end source manifest.

The OnePlusOSS kernel repository and kernel_manifest pages are public, but the inspected pages did not expose an exact CPH2411 `.640` pin. The community ROM maintainer's `.640` firmware requirement describes Android ROM compatibility and is not a stock source manifest: [OnePlusOSS MT6895 kernel repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895), [OnePlusOSS kernel_manifest](https://github.com/OnePlusOSS/kernel_manifest), [Oneplus-10R maintainer instructions](https://github.com/Oneplus-10R/releases).

## Conclusion

Manifest status is **incomplete and insufficient for a reproducible CPH2411 `.640` kernel build**. No exact source release was identified publicly or locally, and the correct source cannot presently be classified as publicly identifiable but missing locally. Preserve the existing baseline and source trees; do not infer or synthesize missing manifest fields.

