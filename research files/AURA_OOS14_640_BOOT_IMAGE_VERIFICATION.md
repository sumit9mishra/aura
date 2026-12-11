# OOS14.0.0.640 Boot Image Verification

**Checked:** 8 December 2026  
**Device reference:** OnePlus 10R India CPH2411 / OP5566L1, MT6895, OxygenOS 14.0.0.640(EX01), Android 14; locked/green, slot `_b` per the existing read-only ADB record.  
**Scope:** Offline verification of the retained OTA and reconstructed images. No phone command or device write was performed.

## Finding

The retained CPH2411 OOS14 `.640` OTA reconstructs a complete, internally consistent set of **42 target partitions described by its update manifest**, including `boot`, `vendor_boot`, `dtbo`, all three standalone `vbmeta` images, vendor/ODM and vendor modules, and the package's firmware partitions. Each reconstructed file's length and SHA-256 match the target size/hash in the OTA manifest. This is a verified OTA target reference set, **not** a full-device backup or a proven fastboot/service restore kit.

The local payload's declared file hash and metadata hash match. Both OTA signature blocks verify against the `otacert` embedded in the package. That establishes package self-consistency under the included certificate; the certificate was not independently pinned to a OnePlus trust store in this work. The workspace records that the payload came from OnePlus's CPH2411 rollback URL and was previously installed successfully, and the current handset baseline was recorded as `.640`.

## OTA and reconstruction evidence

- Input: [`Recovery/payload.bin`](Recovery/payload.bin), 6,481,355,148 bytes; SHA-256 `547139502ccef49f77160dc23314cce2b1b37ab5353f70bb6ccd3b0458dfa6e8`.
- The `FILE_HASH` in `payload_properties.txt` matches the full payload bytes; `METADATA_HASH` and `METADATA_SIZE` match the header plus manifest. Metadata and payload RSA signatures verify with the package's embedded `META-INF/com/android/otacert`; certificate SHA-256 fingerprint `28e58616f0baef859f43fa81fc29780e221e8e7237ea96dc778790d86988abc6`.
- Manifest: payload major version 2, minor 7, block size 4096; 42 target partition records, each with target size and digest. Every partition's operations were source-independent (`REPLACE`, `REPLACE_BZ`, `REPLACE_XZ`, or `ZERO`); reconstruction succeeded and all 42 outputs match manifest hashes.
- Outputs are isolated at [`Recovery/OOS14_Phase2_20261208/ota_reconstructed/`](Recovery/OOS14_Phase2_20261208/ota_reconstructed/). The machine-readable evidence is [`partition_manifest.csv`](Recovery/OOS14_Phase2_20261208/partition_manifest.csv) and [`analysis_summary.json`](Recovery/OOS14_Phase2_20261208/analysis_summary.json); the dated human-readable record is [`logs/OOS14_Phase2_BootImage_Verification_20261208.txt`](logs/OOS14_Phase2_BootImage_Verification_20261208.txt).
- Existing `Recovery/OOS14` and `Recovery/OOS14_GO` extraction folders were not combined or altered. Two failed earlier extraction attempts left same-sized partial `system.img` placeholders in `images/` and `images_verified/`; they fail the manifest hash and are explicitly **not valid images**. Do not use them. They are preserved at the user's direction.

## Boot-related image inventory

| Target | Image bytes | SHA-256 | Parsed facts |
|---|---:|---|---|
| `boot.img` | 67,108,864 | `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` | `ANDROID!`, header v4, OS version word encodes Android 12 / patch 2024-10; gzip kernel 20,414,992 bytes, decompresses to 49,040,972 bytes and identifies as `5.10.198-android12-9-o-gde711a41f199`; LZ4-frame ramdisk 1,650,965 bytes; v4 `signature_size` 4096. The AVB footer points to an embedded 1,600-byte `AVB0` block after logical boot data. |
| `vendor_boot.img` | 67,108,864 | `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` | `VNDRBOOT`, v4, page 4096; vendor ramdisk 45,249,369 bytes; vendor-ramdisk table 108 bytes with one PLATFORM entry; bootconfig size 0; DTB area 308,024 bytes containing a one-entry DT table whose FDT root reports `mediatek,MT6895` / `MT6895`. This is not by itself a CPH2411 board-specific DT selection. |
| `dtbo.img` | 3,006,464 | `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` | Android DT table v0, 19 entries, 32-byte header and entries, page size 2048. The table's custom IDs do not establish which overlay the bootloader selects on this handset. |
| `vbmeta.img` | 8,192 | `8322c97fdc6c65dd8def8251148e89245fda3fd77c423096ba072a52e29ff9b7` | AVB 1.0 header; SHA256_RSA2048; delegates `boot` (rollback location 3), `vbmeta_system` (2) and `vbmeta_vendor` (4); includes a salted SHA-256 descriptor for `vendor_boot` and hashtree descriptors for `vendor_dlkm` and `odm_dlkm`. |
| `vbmeta_system.img` | 4,096 | `ff65ac0d186c3960ad195e183e0d6572902c92fdf98e87f665db7650824930de` | AVB 1.0; descriptors cover `product`, `system`, and `system_ext` hashtrees. |
| `vbmeta_vendor.img` | 4,096 | `54918121294786439b687e731cdf400162f44717a2d753d9b4a6028a90407cff` | AVB 1.0; descriptor covers the `vendor` hashtree. |

The embedded boot vbmeta has a SHA-256 hash descriptor for `boot`. Both its salted digest and the top-level `vendor_boot` salted digest match the corresponding logical image bytes. For `boot`, the AVB footer says logical image size and vbmeta offset are 22,081,536 bytes, with a 1,600-byte embedded vbmeta block. The full OTA outputs are partition-sized and padded to 64 MiB.

The AVB header hash and RSA signature of all four parsed AVB metadata blocks (top-level, system, vendor and boot-embedded) validate against their embedded 2048-bit keys. The three child public keys exactly match the keys delegated in `vbmeta.img`. This confirms internal AVB structure and delegation consistency; it does **not** prove the top-level key is trusted by this handset because no independent OEM trust-anchor comparison was made. The AVB rollback-index fields in these metadata blocks are zero; the phone's persistent rollback floors are not readable from these files and remain unknown. No descriptor named `dtbo` appears in the parsed AVB descriptor chain; that observation alone does not prove that no earlier boot stage or separate signature check validates DTBO.

## Package metadata caveat

The OTA's standard package metadata and `post-build` identify `CPH2411_14.0.0.640(EX01)` / OP5566L1 and security patch `2024-10-05`, consistent with the live record. Auxiliary metadata also contains older-looking `ota_target_version` text (`CPH2411_11.A.88_8880_202209231035`) and a conflicting `security_patch=2088-04-05`. These fields are retained as a metadata inconsistency, not interpreted as the installed version or as proof of corruption.

The package also contains mixed Android-version metadata across partition groups: system/product/system_ext descriptors identify Android 14, while boot and vendor-side properties identify Android 12 and the kernel release uses the Android 12 KMI label. This is an observed partition-build relationship; it is not silently normalized here and is not, by itself, evidence of corruption. Its precise vendor compatibility meaning should be confirmed against the maintainer?s matching CPH2411 `.640` release inputs.

## What this establishes?and does not

**Established:** the retained OTA yields all 42 manifest targets, the target hashes and sizes agree, the key boot images parse as Android v4 formats, and selected AVB boot relationships/digests are internally coherent.

**Not established:** full-device partition coverage, calibration/NVRAM backup, OEM root-key trust independent of the package, target partition capacity for every image, successful stock restoration after a modified boot chain, service-center/BROM recovery, active DTBO selection, or any custom/native Linux bootability. The package is an OTA payload, not a validated raw-device restore procedure. Do not flash or use its critical MediaTek images as a recovery experiment.

## Sources

- [OnePlus CPH2411/CPH2423 OOS14 rollback package thread](https://community.oneplus.com/thread/1733980920295194629)
- [OnePlus CPH2411 India rollback guidance](https://community.oneplus.com/thread/1496526107371896835)
- [AOSP generic boot partition](https://source.android.com/docs/core/architecture/partitions/generic-boot)
- [AOSP vendor boot partitions](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)
- [AOSP device tree overlays](https://source.android.com/docs/core/architecture/dto/partitions)
- [AOSP AVB descriptor definitions](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/libavb/avb_descriptor.h), [hash descriptor](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/libavb/avb_hash_descriptor.h), [hashtree descriptor](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/libavb/avb_hashtree_descriptor.h), [chain descriptor](https://android.googlesource.com/platform/external/avb/+/refs/heads/main/libavb/avb_chain_partition_descriptor.h)
- Existing records: [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md), [`AURA_RECOVERY_AND_RISK.md`](AURA_RECOVERY_AND_RISK.md), and [`AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md`](AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md).
