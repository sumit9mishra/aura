# Phase 3 - Native Linux Boot Architecture for CPH2411

**Reviewed:** 8 December 2026  
**Target:** OnePlus 10R India CPH2411 / OP5566L1, MT6895, OOS14.0.0.640(EX01), bootloader locked and AVB green.  
**Scope:** Offline architecture and artifact mapping only. No boot attempt, Fastboot entry, image generation, flashing, unlock, or partition write was performed.

## Executive assessment

The OOS14.640 OTA gives AURA a verified reference set for the Android boot chain: Android boot v4, vendor_boot v4, a 19-entry DTBO, vbmeta chain images, and the vendor/ODM firmware and module partitions. It does not provide a native Linux boot image, a tested CPH2411 Linux DT, or a restore path proven after early-boot damage.

A future native Linux boot would need a CPH2411-compatible kernel, board DTB and selected DTBO, bootloader-compatible memory and firmware reservations, a Linux initramfs, a command line, and a correctly packaged boot image. The exact bootloader fixup contract and support for non-writing temporary boot are unknown. Because the handset remains locked, the current signed Android chain cannot be assumed to accept an AURA-built image.

## Observed chain and image roles

| Stage/artifact | Evidence for this handset | Native Linux relevance |
|---|---|---|
| Boot ROM and MediaTek preloader | MT6895 device identity and Android operation are confirmed; low-level binaries and exact chain behavior were not inspected in this phase | Critical early chain; do not replace. Public end-user recovery after damage is not established |
| Little Kernel / bootloader | Device-specific implementation and DT fixups are not documented in the available local evidence | Must load the kernel, pass a correct DT and command line, and reserve firmware memory. Mainline MT6895 xaga work needed a modified nonpublic LK for its DT; this does not prove OnePlus LK behaves identically |
| AVB/vbmeta | OOS14 OTA chain descriptors and image metadata were parsed in Phase 2; phone reports locked/green | Locked chain trusts OEM keys. No user Linux signing route is known. Rollback floors are unknown |
| boot image | OOS14.640 boot image is Android boot header v4 with gzip kernel, Android ramdisk and AVB footer | Likely packaging location for an experimental kernel and a Linux initramfs, but exact CPH2411 bootloader expectations are not validated |
| vendor_boot | v4, with vendor ramdisk table and a single MT6895 DTB table entry in the reconstructed OTA set | Android vendor ramdisks contain Android init/vendor semantics. They cannot be treated as a Linux root initramfs. DTB bytes are a reference, not a proven Linux board description |
| DTBO | 19 entries; selected entry for this handset is not known | Need identify matching board/panel/touch overlay and compatible base DT. Android selection behavior is not a Linux overlay recipe |
| system/vendor/ODM and module partitions | Reconstructed OTA targets include Android userspace, vendor and firmware/module content | These contain Android services, HALs, modules and proprietary firmware. A standalone Linux userspace cannot assume Android integration |

The image-header and partition facts above come from [the Phase 2 parser-verified report](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md). The OTA's internal hashes and AVB descriptors establish internal consistency, not an independently pinned OEM trust anchor or a hard-brick recovery image set.

## Linux boot handoff contract

Before any future image can be considered bootable, the team must document and validate:

1. **Board match:** Exact CPH2411 project/revision, base DTB, DTBO selection and panel/touch variants. The vendor source's shared project-21861 files include project 21862 in some configuration, but do not prove the complete CPH2411 boot DT.
2. **Memory map:** RAM banks, secure-world regions, modem/DSP/GPU carveouts and reserved-memory nodes. A mismatch can corrupt Linux or firmware-owned memory.
3. **Bootloader fixups:** Which nodes the OnePlus bootloader creates or requires, chosen-node properties, serial/boot arguments, memory edits, and how it passes DTB/DTBO and bootconfig. The upstream xaga LK findings are a warning to inspect this early, not a direct CPH2411 result.
4. **Kernel ABI and config:** Either a controlled vendor-kernel adaptation with matching dependencies or a mainline-based CPH2411 port. A stock Android kernel source snapshot alone does not provide a Linux config or prove the vendor boot recipe.
5. **Initramfs and root handoff:** Linux init, device discovery, storage drivers, module loading, firmware loading, root selection and a shell/diagnostic environment. Android ramdisk content is not interchangeable with this.
6. **Packaging:** A v4 boot image or another exact format accepted by this device, with measured kernel/ramdisk/DTB sizes and offsets. Keep the matching vendor_boot and DTBO relationship explicit; do not use generic image defaults.
7. **Trust state:** Exact unlock and AVB behavior, rollback policy, physical confirmation behavior and whether a no-write boot command is supported. These remain unknown for the current handset/build.

## Boot-path states

| Path | Current assessment |
|---|---|
| Continue stock OOS14.640 | Confirmed working, locked and green in saved live ADB logs |
| Boot arbitrary AURA image while locked | No supported route found; assume unavailable unless OnePlus documents a signing/enrollment mechanism |
| OnePlus signs a user-built Linux image | No public developer signing path found |
| Boot a custom image after unlock | Conceptually possible for device-specific development, but has not been tested or authorized; unlock erases user data and changes verified-boot state |
| Temporary no-write boot | Unknown for CPH2411. Do not infer support from generic Fastboot tools or Android fastbootd |
| Write a boot image after unlock | Not an approved action. Requires exact artifacts, a separately accepted risk decision and a service/recovery plan |

## Safe off-device validation sequence

1. Restore read-only access to the existing WSL source tree; record branch, commit, status and hashes without changing either checkout.
2. Reconcile the exact OTA targets from the preserved payload; maintain the verified target directory as immutable reference data.
3. Map project 21862 to source DTS files, built DTB, overlay entry, bootloader fixups and each firmware carveout. Record evidence for every mapping.
4. Establish the vendor kernel build recipe, configuration and toolchain from source documentation or a reproducible known build. Do not create a generic config and label it CPH2411.
5. Separately design a mainline/porting tree and Linux initramfs. Android vendor modules may be used only if their ABI, licensing and Linux interface requirements are proven.
6. Build artifacts off-device only after the user approves the build. Inspect headers, DTB, initramfs contents, sizes and hashes; do not connect this step to a phone write or boot command.
7. Decide on any handset experiment only after exact bootloader behavior and a realistic restore path are established. That is a separate approval gate.

## Current blockers

- Source is a recorded OOS14.500 snapshot, while the phone and verified reference images are OOS14.640.
- WSL access failed with Wsl/E_ACCESSDENIED in this session, so source content and current environment could not be rechecked.
- No verified CPH2411 defconfig, exact vendor build invocation, toolchain pin or DTB packaging recipe is recorded.
- The board DT/DTBO selection, LK fixups and memory reservations are unknown.
- Mainline MT6895 work is early, targets Xiaomi xaga, and reports an LK modification for its test DT.
- A Linux initramfs/root filesystem and boot image do not exist.
- Locked bootloader signing, temporary boot support and hard-brick recovery remain unresolved.

## Sources

- [AOSP generic boot image and boot header documentation](https://source.android.com/docs/core/architecture/partitions/generic-boot)
- [AOSP vendor boot partition format](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)
- [AOSP bootloader locking and unlocking](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking)
- [AOSP Verified Boot and rollback protection](https://source.android.com/docs/security/features/verifiedboot/verified-boot)
- [MT6895 upstream v4 series: xaga scope and modified LK requirements](https://lkml.rescloud.iu.edu/2612.0/02720.html)
- [Phase 2 image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
- [Bootloader/custom boot evidence](AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md)
