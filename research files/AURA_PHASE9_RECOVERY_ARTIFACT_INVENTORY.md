# Project AURA Phase 9 - Recovery Artifact Inventory

**Audit date:** 8 December 2026 (Asia/Kolkata)  
**Scope:** Existing local records and files only. No phone command, source modification, firmware re-extraction, or recovery operation was performed.

## Current recovery baseline: last recorded, not live

The most recent saved live-device observation is [`OOS14_ADB_Baseline_20261208_134617.txt`](../logs/OOS14_ADB_Baseline_20261208_134617.txt), captured 8 Dec 2026 at 13:46:17 +05:30. It records CPH2411 / OP5566L1, MT6895, OxygenOS `CPH2411_14.0.0.640(EX01)`, Android 14 / SDK 34, kernel `5.10.198-android12-9-o-gde711a41f199`, security patch `2024-10-05`, active slot `_b`, locked bootloader, green verified boot, and file-based encryption (`ro.crypto.state=encrypted`, `ro.crypto.type=file`). Phase 9 did not query the phone; its state after that observation is unknown.

Other captures are older and disagree on the active slot:

| Artifact | Recorded content | Interpretation |
|---|---|---|
| `Recovery/rollback-properties.txt` | OOS14 `.640`, CPH2411 / OP5566L1, patch `2024-10-05`, encrypted, locked/green, slot `_a` | Historical Android property snapshot with filesystem timestamp 6 Dec 2026. Not the latest baseline. |
| `Recovery/fastboot-vars.txt` | `product=k6895v1_64`, `current-slot=a`, `unlocked=no`, `secure=yes`; includes selected partition capacities | Historical Fastboot snapshot, filesystem timestamp 6 Dec 2026. No Fastboot command was run in Phase 9. |
| `Recovery/device-properties.txt` | OOS15 `CPH2411_15.0.0.2001(EX01)`, Android 15, patch `2026-10-01`, slot `_b`, locked/green, encrypted | Older OOS15 capture (filesystem timestamp 5 Dec 2026), not evidence of current `.640` state. |
| `Recovery/partition-map.txt` | By-name symlinks, entries show 28 Nov 2026 | Name-to-block aliases only; not partition contents or a backup. |
| `Recovery/rollback-partition-map.txt` | Similar by-name symlinks, entries show 6 Dec 2026 | A later name-to-block snapshot; not a partition dump. |

The `_a` Fastboot/property snapshots and the newer `_b` ADB snapshot cannot be reconciled from existing evidence. They may be from different times; no cause is assumed. The maps identify sensitive partitions such as `nvram`, `nvdata`, `nvcfg`, `protect1/2`, `persist`, `otp`, `proinfo`, `seccfg`, `preloader_raw_*`, `lk_*`, and A/B boot-chain partitions, but no contents for those partitions are backed up here. Device serials in the raw captures are intentionally omitted from this report.

## Windows-visible `C:\AURA\Recovery` inventory

The current Windows-visible recovery directory contains:

- `payload.bin` (6,481,355,148 bytes) and `payload_properties.txt` (431 bytes).
- `META-INF/com/android/metadata` (1,074 bytes), `metadata.pb` (988 bytes), and `otacert` (1,424 bytes).
- `OOS14_Phase2_20261208/analysis_summary.json` (1,643 bytes), `partition_manifest.csv` (8,805 bytes), and `analyze_payload.py` (17,638 bytes).
- Two retained, invalid partial outputs: `OOS14_Phase2_20261208/images/system.img` and `images_verified/system.img`, each 887,975,936 bytes.
- The complete set of 42 reconstructed OTA target images under `OOS14_Phase2_20261208/ota_reconstructed/`, total size 9,062,432,768 bytes. Exact names, individual sizes, and recorded expected/actual hashes are in [`partition_manifest.csv`](../Recovery/OOS14_Phase2_20261208/partition_manifest.csv).

The directories `Recovery/OOS14/` and `Recovery/OOS14_GO/` named in older notes are **not present in the current Windows-visible Recovery directory**. Earlier [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md) describes split OOS14/OOS14_GO outputs in the separate Debian tree. A Phase 9 read-only WSL file listing returned exactly `Wsl/E_ACCESSDENIED`; no retry, WSL repair, or settings change was made. Their current Debian-side presence and contents are therefore unknown, not presumed deleted.

### Reconstructed `.640` target files

Base path for every row: `C:\AURA\Recovery\OOS14_Phase2_20261208\ota_reconstructed\`. The linked CSV contains an `expected_sha256`, prior `actual_sha256`, and `verified` field for each path. Phase 9 rechecked existence and size for all rows; it did not rehash every target.

| OTA partition | Relative artifact path | Bytes | Prior manifest status |
|---|---|---:|---|
| system | `ota_reconstructed/system.img` | 887,975,936 | Verified |
| system_ext | `ota_reconstructed/system_ext.img` | 1,211,506,688 | Verified |
| product | `ota_reconstructed/product.img` | 2,236,416 | Verified |
| vbmeta_system | `ota_reconstructed/vbmeta_system.img` | 4,096 | Verified |
| boot | `ota_reconstructed/boot.img` | 67,108,864 | Verified; hash freshly rechecked |
| vendor | `ota_reconstructed/vendor.img` | 1,071,038,464 | Verified |
| odm | `ota_reconstructed/odm.img` | 1,404,383,232 | Verified |
| my_product | `ota_reconstructed/my_product.img` | 495,783,936 | Verified |
| my_engineering | `ota_reconstructed/my_engineering.img` | 335,872 | Verified |
| my_stock | `ota_reconstructed/my_stock.img` | 1,187,946,496 | Verified |
| my_company | `ota_reconstructed/my_company.img` | 335,872 | Verified |
| my_carrier | `ota_reconstructed/my_carrier.img` | 335,872 | Verified |
| my_region | `ota_reconstructed/my_region.img` | 3,067,904 | Verified |
| my_heytap | `ota_reconstructed/my_heytap.img` | 976,855,040 | Verified |
| my_preload | `ota_reconstructed/my_preload.img` | 2,134,016 | Verified |
| my_bigball | `ota_reconstructed/my_bigball.img` | 1,491,148,800 | Verified |
| my_manifest | `ota_reconstructed/my_manifest.img` | 376,832 | Verified |
| preloader_raw | `ota_reconstructed/preloader_raw.img` | 507,904 | Verified |
| vbmeta | `ota_reconstructed/vbmeta.img` | 8,192 | Verified; hash freshly rechecked |
| vbmeta_vendor | `ota_reconstructed/vbmeta_vendor.img` | 4,096 | Verified; hash freshly rechecked |
| md1img | `ota_reconstructed/md1img.img` | 71,299,072 | Verified |
| spmfw | `ota_reconstructed/spmfw.img` | 20,480 | Verified |
| mcf_ota | `ota_reconstructed/mcf_ota.img` | 33,554,432 | Verified |
| audio_dsp | `ota_reconstructed/audio_dsp.img` | 7,401,472 | Verified |
| pi_img | `ota_reconstructed/pi_img.img` | 8,192 | Verified |
| dpm | `ota_reconstructed/dpm.img` | 266,240 | Verified |
| scp | `ota_reconstructed/scp.img` | 2,080,768 | Verified |
| ccu | `ota_reconstructed/ccu.img` | 180,224 | Verified |
| vcp | `ota_reconstructed/vcp.img` | 1,601,536 | Verified |
| sspm | `ota_reconstructed/sspm.img` | 1,003,520 | Verified |
| mcupm | `ota_reconstructed/mcupm.img` | 634,880 | Verified |
| gpueb | `ota_reconstructed/gpueb.img` | 430,080 | Verified |
| apusys | `ota_reconstructed/apusys.img` | 1,437,696 | Verified |
| mvpu_algo | `ota_reconstructed/mvpu_algo.img` | 61,440 | Verified |
| gz | `ota_reconstructed/gz.img` | 6,115,328 | Verified |
| lk | `ota_reconstructed/lk.img` | 3,887,104 | Verified |
| vendor_boot | `ota_reconstructed/vendor_boot.img` | 67,108,864 | Verified; hash freshly rechecked |
| dtbo | `ota_reconstructed/dtbo.img` | 3,006,464 | Verified; hash freshly rechecked |
| tee | `ota_reconstructed/tee.img` | 864,256 | Verified |
| cdt_engineering | `ota_reconstructed/cdt_engineering.img` | 1,048,576 | Verified |
| odm_dlkm | `ota_reconstructed/odm_dlkm.img` | 348,160 | Verified |
| vendor_dlkm | `ota_reconstructed/vendor_dlkm.img` | 56,979,456 | Verified |

The 42 artifacts match the earlier reconstruction record's exact filenames and target hashes, and all 42 currently exist at the expected byte lengths. At Phase 2, all 42 were fully hashed and matched the payload manifest. Phase 9 freshly rehashed only the payload, the six boot-chain images listed in the hash audit, and the two invalid partial `system.img` files.

## Other firmware directories

`C:\AURA\Firmware\payload.bin` is 7,025,149,815 bytes and its properties identify Android 15 target `CPH2411_11.H.21_3210_202606302334`, patch `2026-07-01`; recorded Base64 `FILE_HASH=ndl8vh4KAD0uItKx9v/38aYsGlUtj6lJE542GwicN8g=`. `C:\AURA\Firmware2\payload.bin` is 7,087,652,465 bytes and identifies Android 15 target `CPH2411_11.H.22_3220_202609230031`, patch `2026-10-01`; recorded Base64 `FILE_HASH=jVxup/sssZmaXlQ3Kfa9pBgHIkqhfD1+TtvSV1dsyH0=`. These are not the OOS14 `.640` package and were not mixed with its extracted images or rehashed in Phase 9. Their Base64 hashes were not independently verified in this audit.

## Inventory decision

The Windows-visible workspace holds a strong, internally verified `.640` OTA reference and all 42 manifest target images, but not a full device dump, complete dynamic-partition map, calibration/identity backup, or validated raw restore kit. The older WSL extraction paths need a read-only inventory through the existing Debian environment when that path is accessible.

