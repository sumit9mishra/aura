# AURA Phase 15 — DTBO 00/04/08 Comparison and Selection Assessment

**Target:** `.640` OTA-verified CPH2411 / project 21862 artifacts. All analysis is offline; overlays were applied only to extracted copies of the stock base DTB.

## Comparison

The stock DTBO table has 19 entries. Entries 00, 04 and 08 are syntactically valid FDT overlays and list project support IDs `0x5565` (21861), `0x5566` (21862) and `0x5567` (21863), mapping those first three projects through support directory `0x5565`. Each contains a Synaptics S3910 touch node and exposes BOE `nt37701a` and Tianma `ili7838a` panel alternatives in its project command line.

| Entry | DT table id / rev | custom fields | `dtsino` | FDT SHA-256 | Offline apply to exact base DTB |
|---:|---|---|---:|---|---|
| 00 | `0x00000000` / `0x00000000` | `0x5565, 0xffff, 0, 0` | 21861 | `4df2616a7024d2928edfd31515c2a0df59f8977138c3d34f92cc877654beafb3` | PASS; merged DTB 461,952 bytes |
| 04 | `0x00000004` / `0x00000000` | `0, 0, 0, 0` | absent | `bba62cbaf5717d3f0fce1d50de5fb979866411886afd507a31f382f7bd763f4e` | PASS; merged DTB 460,950 bytes |
| 08 | `0x00000008` / `0x00000000` | `0x5567, 0xffff, 0, 0` | 21863 | `5d16b21ca78d2056fe66dc18afb39dd0a23ccfd8c9bedbd54a49f41f3f29418a` | PASS; merged DTB 454,542 bytes |

All three compositions passed `dtc -@` and `fdtoverlay` against the exact extracted MT6895 base FDT. They are simulated compositions only. The overlays differ in table markers and in full FDT properties; their parse/apply success does not show which one LK selects or whether additional OnePlus fixups are applied.

## Critical bootloader question

**If AURA changes only the generic boot ramdisk and preserves the exact stock kernel, vendor_boot, DTBO and bootloader firmware, will stock bootloader selection continue without AURA selecting an overlay?**

**Likely yes as an architectural inference, but not proven for this handset.** DTB/DTBO handoff and board matching occur in the existing bootloader/LK flow before the kernel starts. Retaining LK, vendor_boot's one-entry generic MT6895 DTB, and the exact 19-entry DTBO leaves that selection mechanism available. AURA PID 1 would receive the bootloader's chosen/fixed-up tree; it does not need to implement overlay selection.

**What this does not establish:** which entry is selected for physical project 21862; whether LK uses `id`, `rev`, `custom[]`, project properties, EEPROM/PCB data or additional runtime data; whether overlay fixups depend on boot-image metadata; and the actual display/touch pair. No LK selection source, bootloader log or live device query was available. Thus the exact panel remains unresolved.

## Recommendation for the first USB-only milestone

Keep the `.640` `vendor_boot.img`, `dtbo.img`, LK and all boot-chain firmware byte-for-byte unchanged. Do not hand-select 00/04/08. If a future authorized boot becomes supportable, preserving OEM selection is the lowest-assumption design. A panel ambiguity need not itself block a USB-only milestone if stock selection is retained, but boot acceptance, module probe, SELinux and thermal/recovery gates still block physical boot now.

The Phase 14 candidate uses a modified generic ramdisk without the original 4096-byte GKI boot signature and has no OEM AVB authorization. It is **not** accepted by the current locked/green trust state and must remain offline-only.

## Evidence

- Exact 19-entry table, all offsets, marker values, hashes and FDT property strings: [DTBO inventory](phase14-delivery/dtbo-inventory.json)
- Existing saved selection assessment: [Phase 14 DTBO selection log](../logs/AURA_Phase14_DTBOSelectionAssessment_20261209.txt)
- Isolated applied FDT copies: [phase15-delivery/dtbo](phase15-delivery/dtbo/)
- `.640` base FDT and USB provider graph: [Phase 14 implementation report](AURA_PHASE14_OFFLINE_BOOT_IMAGE_IMPLEMENTATION.md)
- AOSP describes DTB/DTBO partitions and bootloader handoff: [AOSP DTB and DTBO](https://source.android.com/docs/core/architecture/dto/partitions)

## Phase 28A.1 live selection update — 10 December 2026

Read-only ADB on the running CPH2411 OOS14 `.640` system returned `ro.boot.dtbo_idx=0` and `ro.boot.dtb_idx=0`. AOSP defines these boot properties as the zero-based DTBO overlay index(es) applied to the base DT and the selected DTB index, respectively; Android init creates the `ro.boot.*` properties from the bootloader-provided parameters. The active overlay entry is therefore **DTBO entry 0 for this boot**, superseding the earlier “active entry unknown” conclusion. The base DTB index is 0.

The retained `.640` `ota_reconstructed/dtbo.img` was independently hashed during Phase 28A.1: 3,006,464 bytes, SHA-256 `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22`, matching the Phase 15 inventory. Entry 0 supports project IDs 21861/21862/21863, including this device's recorded project 21862. Its offline merged candidate is `phase15-delivery/dtbo/merged-00.dtb` (461,952 bytes; SHA-256 `7f2451434a5de6c6e7366aaa65aff23d8b094c3b6e88b4ce2fb801304cb5c25d`).

This establishes the bootloader-reported overlay index, not byte-for-byte identity of the final runtime FDT: OnePlus LK fixups and any runtime mutations remain uninspected. The physical active panel/touch variant is still unknown. Do not manually choose or alter DTBO entries.

Evidence: [`AURA_PHASE28A1_ENGINEERING_RESULTS.md`](AURA_PHASE28A1_ENGINEERING_RESULTS.md), raw ADB log `../logs/AURA_Phase28A1_ReadOnlyEvidence_Corrected_20261210_030917.txt`; [AOSP overlay index and validation](https://source.android.com/docs/core/architecture/dto/compile), [AOSP base DTB index](https://source.android.com/docs/core/architecture/bootloader/dtb-images).
