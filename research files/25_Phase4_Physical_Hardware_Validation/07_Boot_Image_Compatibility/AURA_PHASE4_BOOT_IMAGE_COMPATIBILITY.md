# AURA Phase 4 — Boot Image Compatibility

## Independent offline result

`scripts/AURA_Phase4_VerifyBootCandidate.py` parsed the actual retained v0.4 candidate without ADB/Fastboot. Result: `PASS_OFFLINE_STRUCTURE_AND_HASHES_ONLY`.

| Check | Result |
|---|---|
| Candidate SHA-256 | `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0` |
| Android magic / header | `ANDROID!`, header v4, header size 1,584 |
| Page / total size | 4,096 bytes / 21,278,720 bytes; page-aligned |
| Kernel component | 20,414,992 bytes; SHA-256 `ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f`; exact retained stock kernel identity |
| Generic ramdisk | 855,446 bytes; SHA-256 `e89eb5e094118e03dbe55f85eac68cb76524f61b11e0e6a15ad6ef59fa1115cb`; identical to separate LZ4 component |
| v4 boot signature field | `signature_size=0` |
| Layout | Kernel, ramdisk, page alignment and final file extent agree exactly |
| Size comparison | Below historical same-device 64 MiB `boot_a`/`boot_b` reference; capacity not freshly queried in this phase |
| Integrity | Candidate's 2 manifest entries and published native build's 12 entries match |

## Compatibility remains unproven

AOSP v4 layout and parser acceptance do not establish OnePlus LK acceptance, AVB descriptor acceptance, vendor ramdisk concatenation/precedence, or AURA `/init` execution. The zero boot-signature field is not an OEM AVB signature. The bootloader is presently unlocked and reports orange, but that does not guarantee it will accept this image. Stock `vendor_boot`, DTBO and bootloader must remain untouched; no custom key/signing route has been established. Prior exact-device history records `fastboot boot` as `remote: unknown command`; this was not retested in Phase 4.

**Result:** G03 PARTIAL; G05 PARTIAL; G18 PASS for offline identity/layout only. Candidate remains `UNAPPROVED`; no physical boot or flash.

Evidence log: `../../../logs/AURA_Phase4_BootCandidateAudit_20261210T061521Z.txt` (SHA-256 `f9a37cdebd71c36bd02d2182452847e5041ca82483741f8925b9d18463090836`). AOSP: [boot image header](https://source.android.com/docs/core/architecture/bootloader/boot-image-header), [vendor boot partitions](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions), [generic boot partitions](https://source.android.com/docs/core/architecture/partitions/generic-boot).
