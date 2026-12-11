# Project AURA Phase 4 — CPH2411 DTB/DTBO Mapping

**Date:** 8 December 2026  
**Device baseline:** OnePlus 10R India CPH2411 / MT6895, OOS14 `.640`; locked/green per the retained read-only ADB baseline.  
**Method:** Standard-library parser read the exact reconstructed OTA `boot.img`, `vendor_boot.img`, and `dtbo.img`. It did not extract or rewrite an image, apply an overlay, or contact the phone.

## Image and base-DTB facts

| Item | Observed value |
|---|---|
| `boot.img` | 67,108,864 bytes; SHA-256 `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` |
| `vendor_boot.img` | 67,108,864 bytes; SHA-256 `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` |
| `dtbo.img` | 3,006,464 bytes; SHA-256 `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` |
| DTBO table | Magic `0xd7b7ab1e`; declared total 3,000,488 bytes; header 32 bytes; 32-byte entries; 19 entries; table offset 32; page size 2048; version 0 |
| Embedded base DTB | At offset 45,256,768 in `vendor_boot`; root `model = "MT6895"`, `compatible = "mediatek,MT6895"`; 687 base symbols |

The generic root identification does not name the CPH2411 board. It is consistent with the platform but cannot alone select a board DTS. The OTA's single-entry vendor DTB table and the 19-entry DTBO table are also recorded in [Phase 2 image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md).

## Project-21862 candidate overlays

The handset family code under investigation is **21862 / `0x5566`**. Entries 00, 04, and 08 each contain a `platform_support_project` list including `0x5565` (21861), `0x5566` (21862), `0x5567` (21863), `0x5489`, and `0x548a`.

| DTBO entry | `custom0` metadata | CPH2411-family properties | Base-symbol references |
|---:|---:|---|---:|
| 00 | `0x5565` | Synaptics S3910 touch; BOE NT37701A or Tianma ILI7838A panel alternatives | 79 of 79 names found |
| 04 | `0x0000` | Same family/project list, S3910 touch, and the same two panel alternatives | 70 of 70 names found |
| 08 | `0x5567` | Same family/project list, S3910 touch, and the same two panel alternatives | 79 of 79 names found |

For each candidate, every symbol named by the overlay's external fixups exists in the base DTB's `/__symbols__` node. This establishes that the symbol references have matching targets by name. It is **not** an applied-overlay test: no `fdtoverlay`/`dtc` application, bootloader selection, panel probe, or runtime validation occurred.

The candidate set is structurally relevant to project 21862, but **the active overlay is unknown**. `custom0` values are recorded as metadata; their bootloader-selection meaning has not been established. The `custom0=0` candidate must not be discarded, and entries 00/08 must not be presumed active from their IDs. Both physical panel alternatives appear in each candidate. The exact CPH2411 panel/touch part, wiring, regulator/clock/reset behavior, and runtime probe result remain unknown.

The retained OOS14 ADB log reported blank `ro.boot.project_id` and `ro.separate.soft=21862`. The latter is a software variant property and is not proof that the bootloader selects a particular project ID or overlay. Earlier source inspection found `oplus6895_21861.dts` project-family support for 21862; that likewise does not identify the selected full board DTB.

## Meaning for a Linux port

This mapping narrows the vendor DTBO candidates and verifies their symbol names against the extracted generic MT6895 base DTB. A CPH2411 Linux DT still needs the correct base-board configuration, selected overlay behavior, LK fixups, reserved-memory layout, regulators, clocks, GPIOs, storage, PMIC, touch/display and modem carveouts. The Android DTBO image is evidence about stock configuration; it is not a ready-to-use mainline DT or proof that a Linux kernel will boot.

## Reproduction and evidence

- [Read-only parser](AURA_PHASE4_ReadOnly_DTB_DTBO_Inspector.py)
- [Parser output log](../logs/AURA_Phase4_DTBO_Parse_20261208_190453.txt)
- [Phase 2 reconstructed-image manifest and header analysis](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
- [Phase 3 device-tree/driver research](AURA_PHASE3_CPH2411_DEVICE_TREE_AND_DRIVER_RESEARCH.md)
- [AOSP vendor boot partition format](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)
- [AOSP generic boot partition format](https://source.android.com/docs/core/architecture/partitions/generic-boot)
