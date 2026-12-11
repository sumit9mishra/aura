# Project AURA Phase 10 — OOS14 / OOS14_GO Firmware Reconciliation

**Inspection date:** 9 December 2026  
**Target context:** OnePlus 10R India CPH2411 / OP5566L1, MT6895  
**Scope:** Existing Linux-side extraction files and Windows-visible OOS14 .640 OTA metadata; no extraction or modification.

## Finding

The previously unresolved Linux paths both exist and are accessible:

- /home/sumit/AURA/Recovery/OOS14
- /home/sumit/AURA/Recovery/OOS14_GO

The directories contain a partial image set. OOS14 has one 64 MiB boot.img and one 4 KiB vbmeta_system.img; six other image files are empty. OOS14_GO has six nonzero images and a local SHA256SUMS.txt. That checksum file includes the two OOS14 files plus the six OOS14_GO images. All eight entries pass sha256sum -c when run from /home/sumit/AURA/Recovery.

This proves internal consistency with the local checksum record. It does not, by itself, prove .640 provenance.

## Fresh file inventory and hashes

Fresh SHA-256 values were computed with sha256sum for all .img files in both directories. File MIME types came from file --brief --mime-type.

| Linux artifact | Bytes | MIME/type observation | Fresh SHA-256 | Local SHA256SUMS.txt |
|---|---:|---|---|---|
| OOS14/boot.img | 67,108,864 | application/octet-stream | 69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea | Pass |
| OOS14/dtbo.img | 0 | inode/x-empty | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | Not listed |
| OOS14/odm_dlkm.img | 0 | inode/x-empty | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | Not listed |
| OOS14/vbmeta.img | 0 | inode/x-empty | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | Not listed |
| OOS14/vbmeta_system.img | 4,096 | application/octet-stream | ff65ac0d186c3960ad195e183e0d6572902c92fdf98e87f665db7650824930de | Pass |
| OOS14/vbmeta_vendor.img | 0 | inode/x-empty | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | Not listed |
| OOS14/vendor_boot.img | 0 | inode/x-empty | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | Not listed |
| OOS14/vendor_dlkm.img | 0 | inode/x-empty | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | Not listed |
| OOS14_GO/dtbo.img | 3,006,464 | application/octet-stream | 8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22 | Pass |
| OOS14_GO/odm_dlkm.img | 348,160 | application/octet-stream | 3248b6911edea4fa92fe3da64a77ace2c2a05429c46212737c8f6aa527ce7c5b | Pass |
| OOS14_GO/vbmeta.img | 8,192 | application/octet-stream | 8322c97fdc6c65dd8def8251148e89245fda3fd77c423096ba072a52e29ff9b7 | Pass |
| OOS14_GO/vbmeta_vendor.img | 4,096 | application/octet-stream | 54918121294786439b687e731cdf400162f44717a2d753d9b4a6028a90407cff | Pass |
| OOS14_GO/vendor_boot.img | 67,108,864 | application/octet-stream | e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89 | Pass |
| OOS14_GO/vendor_dlkm.img | 56,979,456 | application/octet-stream | cef4e85a9e72a18079fd45aec05e96b2044ff67790548fccf464dd97b81ea743 | Pass |
| OOS14_GO/SHA256SUMS.txt | 704 | text/plain | Not computed | Checksum record itself |

The .640 Windows inventory in the Phase 9 report records matching target byte lengths for boot, vbmeta_system, vbmeta, vbmeta_vendor, vendor_boot, dtbo, odm_dlkm, and vendor_dlkm. Therefore the nonzero Linux images have filename/size consistency with those previously recorded OTA targets. Size consistency and a local checksum pass are not a direct .640 manifest hash match.

The complete Recovery tree contains 19 additional files under /home/sumit/AURA/Recovery/dtbo_overlays, named overlay_00.dtb through overlay_18.dtb. Their file command MIME result is application/octet-stream. Their existence does not identify which overlay was active on the phone.

## Direct .640 reconciliation status

The Windows OTA inputs were read without extraction:

- /mnt/c/AURA/Recovery/payload_properties.txt
- /mnt/c/AURA/Recovery/META-INF/com/android/metadata
- /mnt/c/AURA/Recovery/OOS14_Phase2_20261208/partition_manifest.csv

The package metadata identifies product CPH2411, project 21862, version CPH2411_14.0.0.640(EX01), post-security-patch-level 2024-10-05, and the 6,481,355,148-byte payload. It also carries an older-looking ota-id / ota_target_version ending in 202209231035 and auxiliary security_patch=2088-04-05 fields; Phase 9 already recorded this metadata inconsistency and the unresolved external certificate pin.

A read-only Python comparison was attempted using the freshly recorded Phase 10 hashes and the Phase 2 CSV. It failed with this exact error:

    SyntaxError: closing parenthesis ']' does not match opening parenthesis '('

The failed comparison was recorded in the evidence log and was not retried. Consequently, Phase 10 does not claim an exact hash match between the Linux images and the .640 OTA manifest. The manifest-based classification remains:

| Artifact group | Phase 10 classification against .640 |
|---|---|
| OOS14/boot.img and OOS14/vbmeta_system.img | Internal SHA256SUMS record match; direct .640 manifest hash comparison not completed; byte lengths are consistent with the prior .640 inventory |
| Six OOS14_GO images | Internal SHA256SUMS record match; byte lengths match the corresponding sizes in the Phase 9 .640 inventory; direct .640 manifest hash comparison not completed |
| Six zero-byte OOS14 image files | Invalid/incomplete placeholders; size mismatch against the corresponding nonzero OTA targets in the prior inventory |
| 19 dtbo_overlays/*.dtb files | Not comparable to a partition target by filename alone; derived overlay files, no Phase 10 manifest hash comparison |

## Reconciliation with earlier phases

- Phase 9 found no OOS14 or OOS14_GO directory in Windows-visible C:\AURA\Recovery. Phase 10 found both directories under the separate Debian ext4 tree at /home/sumit/AURA/Recovery. These findings are compatible.
- Phase 9's Wsl/E_ACCESSDENIED came from a different Windows-origin WSL access path. The user-opened Debian terminal used for Phase 10 accessed the target directories successfully. The prior error did not mean the paths were missing.
- The Windows .640 OTA remains a strong stock reference set with 42 reconstructed targets per Phase 9, but is not a full raw-device recovery set. Phase 10 discovered a useful Linux-side subset, not the missing complete restore capability.

## Confirmed facts

- Both named Linux directories are present and accessible.
- OOS14_GO/SHA256SUMS.txt lists eight cross-directory image paths; all eight pass verification.
- Six OOS14 image files are zero bytes.
- .640 release metadata identifies CPH2411 and the 2024-10-05 post-security patch, while retaining older-looking OTA identifiers and 2088-04-05 auxiliary patch fields.

## Unknowns and recommendation

The original package/extraction provenance, exact Linux-image-to-OTA hash correspondence, and meaning of the OOS14_GO naming convention remain unresolved. The next safe firmware gate is to perform a reviewed, read-only row-by-row comparison of the already-computed hashes with the existing CSV, then record the hash source and classification for each file. Do not re-extract, build, boot, or flash these files.

Evidence: [Phase 10 Debian inventory log](../logs/AURA_Phase10_DebianArtifactInventory_20261209_1054.txt), [Phase 9 recovery inventory](AURA_PHASE9_RECOVERY_ARTIFACT_INVENTORY.md), [Phase 9 firmware hash audit](AURA_PHASE9_FIRMWARE_HASH_AND_PROVENANCE_AUDIT.md).
