# Project AURA Phase 9 - Firmware Hash and Provenance Audit

**Audit date:** 8 December 2026 (Asia/Kolkata)  
**Method:** Read-only `Get-FileHash -Algorithm SHA256` on selected, relevant local artifacts; no extraction or artifact modification.

## Newly recomputed hashes

Command used for each listed file:

```powershell
Get-FileHash -LiteralPath '<exact path>' -Algorithm SHA256
```

| Artifact | Bytes | Newly computed SHA-256 | Comparison / status |
|---|---:|---|---|
| `C:\AURA\Recovery\payload.bin` | 6,481,355,148 | `547139502ccef49f77160dc23314cce2b1b37ab5353f70bb6ccd3b0458dfa6e8` | Matches Phase 2 recorded digest and Base64 `FILE_HASH`; local integrity confirmed. |
| `...\ota_reconstructed\boot.img` | 67,108,864 | `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` | Matches prior record and OTA manifest target. |
| `...\ota_reconstructed\vendor_boot.img` | 67,108,864 | `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` | Matches prior record and OTA manifest target. |
| `...\ota_reconstructed\dtbo.img` | 3,006,464 | `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` | Matches prior record and OTA manifest target. |
| `...\ota_reconstructed\vbmeta.img` | 8,192 | `8322c97fdc6c65dd8def8251148e89245fda3fd77c423096ba072a52e29ff9b7` | Matches prior record and OTA manifest target. |
| `...\ota_reconstructed\vbmeta_system.img` | 4,096 | `ff65ac0d186c3960ad195e183e0d6572902c92fdf98e87f665db7650824930de` | Matches prior record and OTA manifest target. |
| `...\ota_reconstructed\vbmeta_vendor.img` | 4,096 | `54918121294786439b687e731cdf400162f44717a2d753d9b4a6028a90407cff` | Matches prior record and OTA manifest target. |
| `...\images\system.img` | 887,975,936 | `a7f4a6a6162ea85a0cc0351425446343d1f0572b121b2c09781a7db1f1ad798a` | Matches prior known-invalid hash; does **not** match target system SHA-256 `ec2d7d7c662f3ba4dee18edafb37d48ddeb8984adbac4dfd73d40cf3ae403279`. Invalid partial output. |
| `...\images_verified\system.img` | 887,975,936 | `a7f4a6a6162ea85a0cc0351425446343d1f0572b121b2c09781a7db1f1ad798a` | Same invalid partial bytes and target-hash mismatch. Do not use. |

For rows beginning `...`, the exact prefix is `C:\AURA\Recovery\OOS14_Phase2_20261208`. These are newly computed **local file hashes**. They establish byte identity against retained records/OTA target hashes, not vendor authenticity by themselves.

The 6.48 GB payload hash completed in about 21 seconds; the selected image hashes completed in under four seconds combined. No broad hash sweep was performed. Phase 9 also verified, without rereading every image's full content, that all 42 reconstructed target files exist at the `size_bytes` recorded by the CSV and that each row's **previous** `verified=True` and `expected_sha256=actual_sha256` fields agree. The Phase 2 log records the earlier full 42/42 hash verification. Thirty-six target image byte streams were not rehashed in Phase 9.

## Payload and package provenance

`Recovery/payload.bin` is the payload extracted from the CPH2411 rollback OTA. Its local `payload_properties.txt` records:

- `FILE_SIZE=6481355148`
- `FILE_HASH=VHE5UCzO9J93Fg3CMxTM4rGzerU1P3C7bM07BFjfpug=`
- `METADATA_SIZE=247782`
- `METADATA_HASH=hj8PpR1d1Xsc2CH9GukcX9vCFTOpJVDJG1V4FGcaHPs=`
- `android_version=14`, `oplus_rom_version=V14.0.0`, `oplus_separate_soft=21862`
- `POWERWASH=1`, `SPL_DOWNGRADE=1`, and auxiliary `security_patch=2088-04-05`

The payload hash freshly computed in this phase matches the recorded SHA-256. The existing Phase 2 analysis says the Base64 file hash, metadata hash/size, and both OTA signatures validate; its embedded `otacert` fingerprint is `28e58616f0baef859f43fa81fc29780e221e8e7237ea96dc778790d86988abc6`. The signature checks were against the certificate packaged inside this OTA, not an independently pinned OnePlus trust anchor. The raw `otacert` file was not rehashed in Phase 9.

`META-INF/com/android/metadata` identifies `ota-type=AB`, `product_name=CPH2411`, `pre-device=OP5566L1`, `version_name=CPH2411_14.0.0.640(EX01)`, post-build `OnePlus/CPH2411/OP5566L1:14/UKQ1.230924.001/S.1a4ae50_1-37461:user/release-keys`, and `post-security-patch-level=2024-10-05`. It also contains older-looking `ota-id` / `ota_version=CPH2411_11.A.88_8880_202209231035` and `security_patch` / vendor patch `2088-04-05`. The earlier `.640` extraction report treats the latter values as unresolved auxiliary metadata inconsistencies; Phase 9 found the same values. They do not override the matching `version_name`, `post-build`, payload identity, and saved `.640` handset observation, and they do not alone prove corruption.

The workspace records that this package was obtained from the OnePlus CPH2411 rollback URL `https://oxygenos.oneplus.com/10911_sign_CPH2411_11_F_OTA_2360_all_Un8aVE_00011011.zip` and was previously installed successfully through Local Install. The current `Recovery` directory contains the extracted payload and metadata, not an outer `.zip` file; no outer archive hash is recorded here. Therefore:

- **Internal payload integrity:** strongly established by matching payload hash/metadata and prior signature checks.
- **Target identity:** strongly established internally as CPH2411 OOS14 `.640` / OP5566L1, matching the latest saved ADB baseline.
- **Historical vendor origin:** supported by the recorded OnePlus URL, community package listing, and successful prior install.
- **Independent cryptographic vendor authenticity:** not fully established because the certificate was not separately pinned and the original ZIP is not in the current Recovery inventory.
- **Restore capability:** not established by payload integrity; the package remains an A/B OTA payload, not a verified service restore package.

## Other local OTA payloads kept separate

`Firmware/payload.bin` (7,025,149,815 bytes) is Android 15 target `.H.21`, patch `2026-07-01`, and records Base64 `FILE_HASH=ndl8vh4KAD0uItKx9v/38aYsGlUtj6lJE542GwicN8g=`. `Firmware2/payload.bin` (7,087,652,465 bytes) is Android 15 target `.H.22`, patch `2026-10-01`, and records Base64 `FILE_HASH=jVxup/sssZmaXlQ3Kfa9pBgHIkqhfD1+TtvSV1dsyH0=`. Phase 9 did not recompute them because they are not the `.640` recovery payload and are multi-gigabyte inputs unrelated to this exact artifact check. No images were mixed across releases.

