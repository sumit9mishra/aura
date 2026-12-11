# Project AURA Phase 9 - Boot Chain, DTB and DTBO Mapping

**Target reference:** CPH2411 / OP5566L1, OOS14 `14.0.0.640(EX01)`, MT6895  
**Evidence:** OTA target manifest, retained Phase 2 parser/AVB report, Phase 4 DTBO report, Fastboot/ADB snapshots. No image was applied and no device interface was used.

## Mapping from the single `.640` OTA payload

All listed files are under `C:\AURA\Recovery\OOS14_Phase2_20261208\ota_reconstructed\`. The Phase 2 manifest ties each target to the one `Recovery/payload.bin`; current sizes and the six freshly checked hashes agree with the retained record. The complete per-target name, size, and prior hash fields are in [`partition_manifest.csv`](../Recovery/OOS14_Phase2_20261208/partition_manifest.csv).

| Component | Local artifact / bytes | Package and boot-chain relationship | Remaining evidence / confidence |
|---|---|---|---|
| `boot` | `boot.img`, 67,108,864 bytes; fresh SHA-256 `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` | OTA target. Android boot header v4; compressed kernel identifies `5.10.198-android12-9-o-gde711a41f199`; ramdisk is LZ4-framed; embedded AVB footer/vbmeta contains a boot hash descriptor. Top vbmeta delegates the boot key at rollback location 3. | Package/provenance **high internally**; external OEM trust key **not independently pinned**. |
| `vendor_boot` | `vendor_boot.img`, 67,108,864 bytes; fresh SHA-256 `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` | OTA target; v4. Contains vendor ramdisk and one-entry MT6895 DTB table; top vbmeta includes salted vendor_boot hash descriptor. | Exact file/package **high internally**; board-specific DTB identity unresolved. |
| `dtbo` | `dtbo.img`, 3,006,464 bytes; fresh SHA-256 `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` | OTA target; DT table v0 with 19 entries. Phase 4 parser mapped entries 00/04/08 as project-21862 candidates. | Whole-image hash/package **high internally**; active candidate and selection rule unknown. No separate per-entry hash file is recorded. |
| `vbmeta` | `vbmeta.img`, 8,192 bytes; fresh SHA-256 `8322c97fdc6c65dd8def8251148e89245fda3fd77c423096ba072a52e29ff9b7` | OTA target; top AVB block delegates boot, system and vendor keys; includes vendor_boot and vendor/ODM DLKM descriptors. | Internal signature/delegation **verified** using embedded keys; device trust anchor and persistent rollback floors unknown. |
| `vbmeta_system` | 4,096 bytes; fresh SHA-256 `ff65ac0d186c3960ad195e183e0d6572902c92fdf98e87f665db7650824930de` | OTA target, delegated by top `vbmeta`; system/product/system_ext hashtrees. | Internal chain **verified**; OEM root pin unknown. |
| `vbmeta_vendor` | 4,096 bytes; fresh SHA-256 `54918121294786439b687e731cdf400162f44717a2d753d9b4a6028a90407cff` | OTA target, delegated by top `vbmeta`; vendor hashtree. | Internal chain **verified**; OEM root pin unknown. |
| `system`, `system_ext`, `product`, `vendor`, `odm` | Respective OTA targets: `system.img` 887,975,936; `system_ext.img` 1,211,506,688; `product.img` 2,236,416; `vendor.img` 1,071,038,464; `odm.img` 1,404,383,232 bytes | Separate payload target images. AVB metadata contains corresponding logical image hashtree descriptors. These are not a single `super.img`. | Prior 42-target manifest/hash verification exists; Phase 9 checked their presence/size, not a fresh full-file hash. |
| `vendor_dlkm`, `odm_dlkm` | `vendor_dlkm.img` 56,979,456; `odm_dlkm.img` 348,160 bytes | OTA targets; top vbmeta has hashtree descriptors for both. They contain Android vendor-kernel module files, not a mainline-compatible module set by implication. | Package target status **high internally**; individual module extraction/path/hash not rechecked in Phase 9. |
| Kernel image | No separate kernel file; compressed kernel is inside `boot.img` | Embedded kernel string matches saved OOS14 ADB baseline. | Kernel bytes have no independent source commit/config provenance. |
| Base DTB | No standalone `.dtb`; one base DTB table entry is embedded in `vendor_boot.img` | FDT root identifies only `mediatek,MT6895` / `MT6895`. | CPH2411 full-board DTS selection is **unknown**. |
| DTBO entries | No separate overlay files in the current Windows-visible recovery tree | 19 entries live inside `dtbo.img`; project 21862 candidates are 00/04/08. | Active entry and physical panel/touch pair **unknown**. |
| `super` / dynamic-partition metadata | No `super.img` target and no separate dynamic-partition metadata artifact in the 42-target output | Historical Fastboot snapshot lists physical `super` as non-slotted with size `0x2e0000000`; OTA updates named target partitions individually. | Full super geometry/group metadata and a raw super image **missing**. |
| Recovery / `init_boot` | No `recovery.img` or `init_boot.img` among 42 targets | Phase 2 report explicitly records these absences. | No extracted recovery image to use as a repair path. |
| `userdata` and identity/calibration partitions | No payload targets for userdata, NVRAM, NVDATA, NVCFG, protect, persist, OTP, proinfo, or similar private data | Device partition map lists some of these names, but contains only aliases. | No contents or verified backups; not part of this OTA target set. |

Other OTA targets in the same 42-row manifest include `preloader_raw`, `lk`, `tee`, `gz`, `md1img`, `spmfw`, `mcf_ota`, `audio_dsp`, `pi_img`, `dpm`, `scp`, `ccu`, `vcp`, `sspm`, `mcupm`, `gpueb`, `apusys`, `mvpu_algo`, `cdt_engineering`, and the `my_*` partitions. Their presence establishes OTA targets, not permission or safety to write them as raw images.

## Partition map and slot caveat

The captured Fastboot variables list A/B slots for `boot`, `vendor_boot`, `dtbo`, and each vbmeta partition, with historical capacities of 64 MiB for boot/vendor_boot, 8 MiB for dtbo/vbmeta, and a non-slotted `super`. These values are only from that saved snapshot. `rollback-properties.txt` and `fastboot-vars.txt` say slot `_a` / `a`; the newer saved ADB baseline says `_b`. Current slot after the baseline capture is unknown. The text partition maps are symlink/alias listings, not partition dumps, capacity maps for every partition, or restore proofs.

## DTB/DTBO selection findings

The `.640` DTBO candidate entries 00, 04 and 08 list project `0x5566` (21862) among supported projects and include Synaptics S3910 touch configuration plus BOE NT37701A / Tianma ILI7838A panel alternatives. Their `custom0` values are 0x5565, 0, and 0x5567 respectively. Phase 4 found all named external fixup symbols in the embedded base-DTB symbol table. These facts establish structural relevance only. They do not establish bootloader selection semantics, active entry, exact base board, or installed panel/touch pair.

The existing AVB parser found no descriptor named `dtbo` in the parsed chain. That does not prove the DTBO is unchecked by an earlier boot stage or another mechanism. Parsed AVB metadata has zero rollback-index fields; the device-stored rollback floors were not inspected and remain unknown. The embedded RSA keys verify the OTA images' internal chain but were not independently pinned to an OEM trust anchor.

## Assessment

There is enough consistent offline data for a **paper-only** boot-chain format and dependency discussion: the `.640` payload target images, header formats, DTB/DTBO container, and AVB relationships are described. There is not enough evidence to select or assemble a CPH2411 boot image, prove full board/overlay compatibility, or recover from an image rejected by the bootloader. No image mixing, rewriting, or device use is justified.

