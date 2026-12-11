# AURA Phase 4 — CPH2411 Exact Device Tree Validation

## Confirmed runtime selection

Read-only ADB on CPH2411 / project 21862 reported `ro.boot.dtb_idx=0` and `ro.boot.dtbo_idx=0`. AOSP defines the DTB index as the zero-based selected tree and `androidboot.dtbo_idx` as the zero-based DTBO entries applied by the bootloader, in order. Thus the recorded boot reports base DTB 0 and overlay entry 0. This is stronger than the earlier “active entry unknown” assessment; it does not reveal final bootloader fixups.

The retained `.640` `dtbo.img` is 3,006,464 bytes, SHA-256 `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22`. Static parsing identifies 19 entries. Entry 0's overlay FDT SHA-256 is `4df2616a7024d2928edfd31515c2a0df59f8977138c3d34f92cc877654beafb3`; its support fields include project IDs 21861/21862/21863. Offline application to the exact base candidate produced a 461,952-byte merged DTB, SHA-256 `7f2451434a5de6c6e7366aaa65aff23d8b094c3b6e88b4ce2fb801304cb5c25d`.

## Remaining device-tree uncertainties

- Android shell cannot read `/sys/firmware/devicetree/base/model` or `/compatible`; final post-LK FDT bytes and property mutations are not available.
- Entry 0 carries BOE and Tianma display alternatives and a Synaptics S3910 touch node. The active panel/touch SKU and any LK/EEPROM fixups remain unknown.
- Static merged-tree thermal providers differ from Android's runtime thermal-core count (42 static zones versus 51 runtime zones in existing inventory). Android-only dynamic zones and provider registrations must be mapped before a native policy is enabled.
- Preserving the exact stock `vendor_boot`, DTBO and LK leaves OEM selection in place as the least-assumption design. Manually choosing a different overlay or editing DTBO is unsupported and out of scope.

**Result:** PARTIAL. Project/overlay consistency is established; exact final FDT and panel are not. Do not modify or hand-select the DTB/DTBO.

Evidence: the Phase 4 live ADB log; [`AURA_PHASE15_DTBO_SELECTION.md`](../../AURA_PHASE15_DTBO_SELECTION.md); retained `phase14-delivery/dtbo-inventory.json`. AOSP references: [DTO compile and verify](https://source.android.com/docs/core/architecture/dto/compile) and [DTB images](https://source.android.com/docs/core/architecture/bootloader/dtb-images).
