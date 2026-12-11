# AURA Phase 14 - Offline Boot Image Implementation

**Date:** 9 December 2026  
**Status:** Offline candidate v0.2 built, reproducible, and structurally validated. It uses the exact hash-verified OOS14.640 stock kernel and legacy LZ4 ramdisk framing compatible with the preserved stock generic/vendor ramdisks. This does not establish permission or compatibility to boot on the phone. AVB signing, exact module CRC closure, selected DTBO/board fixups, and native-init behavior remain open.  
**Safety:** Host-side work only. No phone, ADB, Fastboot, unlock, root, flash, partition write, slot change, hardware-control write, or original firmware modification.

## Result

A standalone Android boot v4 candidate was constructed in the isolated Debian Phase 14 workspace. The initial v0.1 draft used gzip for the generic ramdisk. Inspection of the exact vendor ramdisk and AOSP boot format requirements showed that was incompatible with the LZ4 vendor ramdisk; it is retained only as aura-cph2411-oos14-640-boot-v0.1-gzip-incompatible.not-for-boot.img. Candidate v0.2 uses the same legacy LZ4 frame format as both stock ramdisks. The Phase 13 accepted gzip archive was not changed.

The candidate is an offline engineering artifact, not a boot-ready or flash-ready image. It has no OEM GKI boot signature and no valid AVB signature/footer for the altered content. The handset bootloader remains locked; no phone test is authorized by this work.

## Verified inputs and provenance

The stock inputs were compared against the Phase 2 reconstructed OOS14.0.0.640 OTA partition manifest. The manifest records the expected and actual hashes equal for these artifacts.

| Input | Verified source | SHA-256 |
|---|---|---|
| Stock boot.img | Recovery/OOS14_Phase2_20261208/ota_reconstructed/boot.img; byte-identical to Phase 14 input | 69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea |
| Stock vendor_boot.img | Same reconstructed OTA set | e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89 |
| Stock dtbo.img | Same reconstructed OTA set | 8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22 |
| Extracted stock kernel | From verified boot.img | ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f |
| Phase 13 accepted initramfs v0.2 gzip | /home/sumit/AURA/experiments/phase13/out/initramfs/aura-initramfs-v0.2.cpio.gz | e0785c3f9a4bac5e77c2acdeb56e54d74f152c0e4454f6cde6a3ef3d5d1e6dd6 |

The OTA manifest is Recovery/OOS14_Phase2_20261208/partition_manifest.csv; Phase 2 recorded 42 reconstructed targets passing expected size and SHA-256 validation. Phase 10 documented uncertainty around separate OOS14 and OOS14_GO folder labels; direct hash equality now establishes that the boot/vendor_boot/DTBO bytes used here equal the verified reconstructed targets.

The builder is AOSP platform/system/tools/mkbootimg, commit d2bb0af5ba6d3198a3e99529c97eda1be0b5a093. The isolated LZ4 encoder is Debian lz4 version 1.10.0-4, downloaded from the configured Debian Trixie repository and extracted under the Phase 14 tools directory only; it was not installed system-wide. Its .deb SHA-256 is 46462967f67af3084e2f051b3c7d1e797ac4d7a829b2d9b6259e2fc1f33b5063. Acquisition and encoding evidence is in ../logs/AURA_Phase14_LZ4ToolAcquisition_20261209.txt.

## Candidate structure and offline validation

| Property | Observed |
|---|---|
| Output | research files/phase14-delivery/aura-cph2411-oos14-640-boot-v0.2.img |
| SHA-256 | 77d7e5d3d979dce75c634103dd104ed55588d4452126a9a1c772a2238b2e5cb0 |
| File size | 23,617,536 bytes |
| Exact OTA boot target size | 67,108,864 bytes |
| Header | Android boot image v4; page size 4096 |
| Kernel component | 20,414,992 bytes; extracted candidate kernel compares byte-for-byte with verified stock kernel |
| Ramdisk component | 3,194,001 bytes; extracted candidate ramdisk compares byte-for-byte with the Phase 14 LZ4 ramdisk |
| OS header fields | 12.0.0 and 2024-10, preserved from the stock boot parser output |
| Boot signature field | 0 bytes; the old 4096-byte signature was deliberately not copied onto changed content |
| Reproduction | Two independent Phase 14 builder runs produced byte-identical images |
| Ramdisk tests | Legacy LZ4 integrity test, decompression round trip, CPIO listing, and stock legacy-LZ4 magic comparison passed; generic ARM64 QEMU decoded the LZ4 initramfs and reached AURA_INIT_READY and the first shell marker |
| Structure and capacity | Official AOSP unpacker parsed both images; 23,617,536-byte image is 4096-byte aligned and below the 67,108,864-byte manifest boot target |

The LZ4 ramdisk artifact is research files/phase14-delivery/aura-initramfs-v0.2.cpio.lz4, SHA-256 4148ae52549c280a56de9586cfea5cc0004772069c47913214574510f8a81ed4. The raw CPIO payload hash is 4d12d260aaeb277ae47a491ee48cf8f19aebc3fd1315de32bba946f6ccb338fd.

AOSP specifies that the bootloader concatenates the selected vendor ramdisk(s) and generic ramdisk into initramfs, with the generic ramdisk loaded last, and that both use the same compression format. The exact stock generic and vendor ramdisks begin with legacy LZ4 magic 02 21 4c 18; the Phase 14 ramdisk has the same four-byte format marker and round-trips to the original CPIO. This resolves the compression-format mismatch, but does not emulate the OnePlus bootloader's ramdisk selection or fixups. [AOSP vendor boot partition format](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions)

The full command output is retained at [Phase 14 offline validation log](../logs/AURA_Phase14_OfflineValidation_20261209.txt). A generic ARM64 QEMU LZ4 boot passed with the guest serial log at ../logs/AURA_Phase14_QEMU_LZ4Initramfs_20261209.txt; the first 12-second deadline expired before guest startup completed and is preserved separately at ../logs/AURA_Phase14_QEMU_LZ4Initramfs_ShortTimeout_20261209.txt. This tests the Debian QEMU kernel only, not the MT6895 kernel. DT table parsing and USB provider observations are summarized in [Phase 14 DTB evidence](../logs/AURA_Phase14_DTBUProviderEvidence_20261209.txt). Artifact hashes are in phase14-delivery/phase14-artifact-sha256.txt. LZ4 acquisition details are in ../logs/AURA_Phase14_LZ4ToolAcquisition_20261209.txt. The read-only search supporting the module CRC blocker is ../logs/AURA_Phase14_KernelCRCArtifactSearch_20261209.txt. Overlay table findings are in ../logs/AURA_Phase14_DTBOSelectionAssessment_20261209.txt. The reproducible build/check script is in phase14-delivery/scripts/AURA_Phase14_OfflineValidation.sh.

## Stock vendor_boot and DT evidence

The verified vendor_boot is header v4, 4096-byte page size, with one platform ramdisk row (type 1, empty name, offset 0, size 45,249,369 bytes), one 308,024-byte DT-table payload, and no bootconfig bytes. The vendor ramdisk is legacy LZ4. The DT payload uses the AOSP DT-table magic 0xd7b7ab1e; its header declares one entry. The FDT entry begins at offset 64 and has size 307,960 bytes. The extracted FDT root identifies model = MT6895 and compatible = mediatek,MT6895. It is not by itself a project-21862 board selection.

The decompiled FDT is delivered as phase14-delivery/dtb-entry0.dts; the extracted FDT as phase14-delivery/dtb-entry0.dtb. The exact DTBO table inventory is in phase14-delivery/dtbo-inventory.json. The original vendor_boot remains untouched. AOSP describes this magic and DT-table structure in [DTB and DTBO partitions](https://source.android.com/docs/core/architecture/dto/partitions).

### DTBO overlay table and selection evidence

The manifest-verified .640 DTBO image has AOSP table magic 0xd7b7ab1e, version 0, page size 2048, and 19 entries. The new read-only parser validated table bounds and each contained FDT; dtc returned successfully for all 19. Full row metadata, offsets, sizes, IDs, custom fields, FDT property strings and hashes are in phase14-delivery/dtbo-inventory.json and ../logs/AURA_Phase14_DTBOInventory_20261209.txt.

- Entry 00 has custom0 0x5565 (21861) and dtsino 21861. Its FDT explicitly lists platform_support_project values 0x5565, 0x5566, 0x5567 and maps those first three IDs to directory 0x5565.
- Entry 08 has custom0 0x5567 (21863) and dtsino 21863. Its FDT has the same supported-project list and directory mapping.
- The handset project ID 21862 is 0x5566. Thus both entries have a source-level mapping that includes 21862 and routes it through the 21861 support directory. Their table custom0 and dtsino values differ, so project ID support alone does not establish which one is selected.
- Entries 00, 04, and 08 each include S3910 touch-controller data and BOE/Tianma panel alternatives in platform_support_project_commandline. The table custom0/dtsino markers differ, and entry 04 has zero custom fields/no dtsino. These differences leave selection ambiguous.
- The existing CPH2411 vendor-kernel device-tree mapping similarly lists projects 21861/21862/21863 under the 21861 support directory; see the Phase 6 board/DT mapping report. This is cross-source support evidence, not proof of the bootloader's active overlay.

**Inference:** entries 00, 04, and 08 are plausible variants for the 21861/21862/21863 support group. **Unknown:** which overlay OnePlus/MediaTek LK selects, whether it composes additional entries, and what boot-time DT fixups it applies. No device query or bootloader log was obtained; the active overlay remains unresolved.
Observed USB/Type-C wiring in the base FDT:

- /soc/usb0@11201000 is compatible with mediatek,mtu3 and mediatek,mt6895-mtu3, has dr_mode = otg, maximum-speed = high-speed, usb-role-switch, vusb33-supply, clock references, and USB2/USB3 PHY references.
- Its phys property references the USB2 and USB3 children under /soc/usb-phy0@11e40000, whose compatible is mediatek,xsphy; this is consistent with the phy-mtk-xsphy platform module.
- A graph endpoint links the controller to /extcon_usb. The latter names type_c_port0; the MT6375 TCPC node is under the I2C controller, with Type-C/charger relationships. The FDT also contains a second USB controller/host path.
- The source-level graph contains power, clocks, PHY, TCPC, extcon, and endpoint relationships. This is useful wiring evidence, but is not proof of the selected overlay, real probe success, regulator correctness after Android init removal, or UDC enumeration.

DT compiler warnings were emitted for unrelated vendor properties (for example, reg_format and dma_ranges_format). The FDT was parseable after extracting its table entry. No DT node was edited or recompiled.

## USB/Type-C module dependency closure

The platform-ramdisk module files and metadata are from the exact hash-matched vendor_boot target and advertise vermagic 5.10.198-android12-9-o-gde711a41f199 SMP preempt mod_unload modversions aarch64.

| Module | Stock load-list position | modules.dep dependency | SHA-256 |
|---|---:|---|---|
| phy-mtk-xsphy.ko | 3 | none recorded | 23cacfcdbef41264de77b8f1cb091ffb68747cac6ed4bd405d47b54b1f94da39 |
| mtu3.ko | 5 | none recorded | 9160653f67b44ae8d785cb8ae9afa14a884892d7cc9bc47558073a97e6b69f5a |
| mux_switch.ko | 6 | none recorded | 130a6004a140090799e482b062f7f7b3ee84f8a0da625f0f438a561edc14375d |
| tcpc_class.ko | 9 | pd_dbg_info.ko | 9157177853ad829c7abc30ce2663e013279b5548b9c4c2ede43d3f781b1c62c7 |
| tcpc_mt6375.ko | 10 | tcpc_class.ko, pd_dbg_info.ko | 4ca0b4c400cf1d259ffadd5c0f78450bf57bb3cb485e70f1cc180c9ca9201f24 |
| extcon-mtk-usb.ko | 11 | tcpc_class.ko, pd_dbg_info.ko | b0a8249ba0cf4b7aee8f7249fed007cbea0b749c2896c1befbe707a91e17026f |
| pd_dbg_info.ko | dependency | none recorded | 5d7462b91f520ef4c5b0048ef626dcb7910969d85cee2dcd4e04f25bb056cdb3 |

At the modules.dep and artifact-hash level, the USB/Type-C transitive dependency closure is now mapped: the additional module is pd_dbg_info.ko, present in the extracted platform ramdisk. modules.softdep records no USB-specific soft dependency. This does not establish that every listed module is required for a read-only USB diagnostic or that loading it under a native PID 1 works.

**Unresolved CRC compatibility:** all modules carry modversions vermagic, but the exact .640 kernel build's Module.symvers/equivalent exported CRC table and matching vmlinux are not present in the evidence set. Matching vermagic is not a symbol-CRC check. The public CPH2411 Android 14 source corresponds to .500, so its symbol table cannot be substituted as an exact .640 proof. Do not load these modules into the kernel until CRC compatibility is proven.

## Initramfs, SELinux, and Android dependencies

The extracted stock generic ramdisk contains /init, a statically linked Android 31 ARM64 executable with mode 0750. The platform vendor ramdisk contains Android-oriented files including /system/bin/init (dynamically linked with /system/bin/linker64), first_stage_ramdisk/fstab.mt6895, init.environ.rc.patch, and the stock modules. The AURA archive supplies its own static ARM64 /init and diagnostic programs. It does not implement Android init policy, parse the vendor init configuration, mount the Android fstab targets, load the vendor modules, load Android SELinux policy, or reproduce OnePlus LK fixups.

The stock kernel config enables SELinux. The Phase 13 PID 1 neither loads Android policy nor disables SELinux. The effective early-boot SELinux state and permission behavior for this native init path are unknown; no permissive/disabled policy is proposed. AOSP's Android init policy sequence is not proof that a native init can operate with this vendor policy and filesystem state.

## AVB, signing, and boot/recovery risk

The reconstructed stock boot target is AVB-protected per Phase 2's offline firmware validation. Its original v4 boot header includes a 4096-byte boot_signature. Candidate v0.2 contains modified ramdisk bytes, has a zero-length boot signature, and has no OEM-authorized replacement signature or AVB footer/descriptor chain. The old signature cannot be retained as valid for changed contents. The stock bootloader is locked and its device state is green in the last recorded device baseline. The candidate is expected to fail locked verified-boot authentication and must not be booted or flashed.

The candidate is below the manifest boot target capacity, but size fit is not a signing or boot-compatibility result. No unlocked-mode test or recovery rehearsal was done. The stock OTA reconstruction is a useful firmware reference, not a complete raw-device backup or a demonstrated hard-brick recovery path. No recovery claim is made.

AOSP distinguishes the v4 boot_signature used for GKI certification from the full device Verified Boot trust chain. The private OnePlus signing key is unavailable; no OEM-authorized custom signing workflow was found in the project evidence. [AOSP generic boot partition format](https://source.android.com/docs/core/architecture/partitions/generic-boot)

## Acceptance and remaining blockers

**Passed offline gates**

1. Phase 13 mock cases (6), deterministic initramfs rebuild, and all seven QEMU acceptance cases passed; see [Phase 13 QEMU acceptance log](../logs/AURA_Phase13_QEMUAcceptance_v0.2_20261209.txt).
2. Phase 13 v0.2 archive hash is e0785c3f9a4bac5e77c2acdeb56e54d74f152c0e4454f6cde6a3ef3d5d1e6dd6. Two Phase 12 archive copies match at 2d05500a851cb6674a4103f69d21421560a56fabd28ebdc81ebc1977d88d15bc.
3. The LZ4 ramdisk round trip and frame match, generic ARM64 QEMU initramfs boot, two identical boot image builds, AOSP unpack/parse, component identity, and candidate capacity and 4096-byte alignment checks passed.
4. The verified stock boot input matches the Phase 2 OTA manifest exactly.

**Still open before any device boot discussion**

- Exact .640 exported symbol CRC comparison for the module set.
- Deterministic CPH2411 project-21862 DTB/DTBO selection and OnePlus/LK tree fixups, despite the base DTB/provider relationships now being visible.
- Early native-init behavior with the unchanged vendor platform ramdisk, including ownership/duplicate paths and SELinux policy.
- Bootloader handling of modified images while locked and an OEM-authorized signing or a separately approved unlocked path.
- Tested non-destructive recovery route and physical safety/console/power procedures.

The milestone reached is the first reproducible offline CPH2411 .640 kernel + native-initramfs boot-image candidate. The next safe technical milestone is CRC and DTBO-selection closure using existing exact-version artifacts and source; any actual boot-path decision remains separate and prohibited under current instructions.

## Deliverables

- Candidate boot image: research files/phase14-delivery/aura-cph2411-oos14-640-boot-v0.2.img
- Stock-format LZ4 initramfs: research files/phase14-delivery/aura-initramfs-v0.2.cpio.lz4
- Build and offline acceptance script: research files/phase14-delivery/scripts/AURA_Phase14_OfflineValidation.sh; QEMU LZ4 check script: research files/phase14-delivery/scripts/AURA_Phase14_QEMU_LZ4Initramfs.sh
- Extracted exact base FDT and decompiled FDT: research files/phase14-delivery/dtb-entry0.dtb and dtb-entry0.dts; 19-entry DTBO inventory: phase14-delivery/dtbo-inventory.json
- Full validation output: logs/AURA_Phase14_OfflineValidation_20261209.txt
- Phase 13 archive, checksums and execution logs remain in research files/phase13-delivery and logs.
