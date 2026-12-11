# CPH2411 Temporary Fastboot Boot Capability

**Checked:** 8 December 2026  
**Device:** OnePlus 10R CPH2411 / OP5566L1, OOS14 `.640`; no Fastboot-mode entry or command was attempted.

## Finding: Unknown

There is not enough exact-device evidence to classify `fastboot boot <image>` as supported on the CPH2411 bootloader. No OnePlus documentation, maintainer procedure, source-code proof or independently verified CPH2411 report confirming a successful temporary boot was found.

This is **unknown**, not proof that the bootloader rejects the command. Do not infer support from generic Android platform-tools, the existence of `fastbootd`, custom ROM images, or the maintainer's use of `fastboot flash`.

## Evidence reviewed

1. The current [unofficial LineageOS maintainer README](https://github.com/Oneplus-10R/releases) documents `fastboot flash --slot=all boot`, `dtbo` and `vendor_boot`, then `fastboot reboot recovery`. It does not document `fastboot boot`.
2. The README requires an unlocked bootloader and the OOS14 `.640` baseline for CPH2411/CPH2423. Its installation path writes boot-related partitions and formats data; it is not a temporary-boot test.
3. Exact-device community posts establish general bootloader/Fastboot and flashing activity, but the sources reviewed did not provide a verifiable temporary-boot result for CPH2411, CPH2423 or PGKM10.
4. AOSP's `fastbootd` documentation describes userspace Fastboot for logical-partition operations. `fastbootd` is distinct from the bootloader Fastboot implementation and does not establish `fastboot boot` behavior.

## What a supported temporary boot would mean

If this bootloader supports the command, it may load a compatible image into memory without writing that image to a boot partition. That can reduce partition-write risk, but it is not automatically safe: an incompatible kernel, header, DTB, ramdisk or memory map can hang or reset the phone. A locked bootloader may refuse unsigned content. A successful Android temporary boot would not prove that Linux has usable hardware drivers.

The CPH2411 image set uses Android boot header v4, a separate v4 `vendor_boot`, a DTB table and a separate DTBO partition. Any future test would need to match the bootloader's accepted container format and exact board memory/DT selection. There is no validated CPH2411 `fastboot boot` image contract today.

## Safe status and future evidence gate

- Do not enter Fastboot or send a command during this read-only phase.
- Do not use `fastboot boot` as a recovery shortcut or assume it is non-destructive until the exact bootloader implementation is supported by a maintainer or a separately authorized, recovery-ready test.
- Before any future test decision, require a known-good full stock restore path, verified exact image set, recovery availability, data backup, written CPH2411 model/firmware confirmation, and explicit user authorization. First establish whether unlocking is needed; no temporary-boot support is assumed while locked.

## Sources

- [Oneplus-10R maintainer installation instructions](https://github.com/Oneplus-10R/releases)
- [AOSP fastbootd](https://source.android.com/docs/core/architecture/bootloader/fastbootd)
- [AOSP generic boot and vendor_boot formats](https://source.android.com/docs/core/architecture/partitions/generic-boot) and [vendor_boot](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)
- Device image facts: [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md).
