# AURA Phase 13 — Stock Kernel Integration and USB Diagnostic Userspace

**Date:** 9 December 2026  
**Status:** Phase 13 acceptance PASS and closed: six mock cases, deterministic archive reproduction, three normal QEMU boots, and all four fault-injection QEMU cases passed. Final Phase 13 archive SHA-256 is e0785c3f9a4bac5e77c2acdeb56e54d74f152c0e4454f6cde6a3ef3d5d1e6dd6. The Phase 12 baseline was compared byte-for-byte and is unchanged. USB module metadata closure is improved; symbol CRC, DT/overlay, init policy and physical hardware compatibility remain open for Phase 14. No device interaction occurred.
**Device state:** No phone, ADB, fastboot, partition, source checkout, or WSL configuration was changed in this phase.

## Executive result

Phase 13 completed its accepted ARM64 diagnostic userspace and initramfs v0.2, six mocks, reproducibility check, and the complete seven-case QEMU suite. All required, optional, no-console, and shell-failure scenarios passed. The archive and raw execution logs are delivered under C:\AURA. A post-run comparison confirms the Phase 12 archive is byte-identical to its Phase 13 input.

**Offline candidate update:** Phase 14 has built a reproducible offline boot v4 candidate using the exact manifest-verified .640 stock kernel and a stock-format legacy-LZ4 AURA ramdisk. This is not suitable for physical boot: AVB/GKI signatures are absent, and module CRC, selected DTBO and native-init behavior remain unresolved. See the Phase 14 report. No phone boot or flash occurred.

## Inputs and provenance

The isolated Debian Phase 13 workspace was created under `/home/sumit/AURA/experiments/phase13/`; source trees and Phase 12 were left in place. Read-only validation recorded that the Phase 12 archive matched its expected hash, the adjacent firmware checksum list validated its inputs, and the selected firmware files were nonzero. The `Recovery/OOS14` placeholders are zero bytes and were not selected.

| Artifact | Source | SHA-256 |
|---|---|---|
| `boot.img` | `Recovery/OOS14/boot.img` | `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` |
| `vendor_boot.img` | `Recovery/OOS14_GO/vendor_boot.img` | `e4df9e193febb9cd834f673346b07591c019bcd5a9187830d5585b1298f4bd89` |
| `dtbo.img` | `Recovery/OOS14_GO/dtbo.img` | `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` |
| `vendor_dlkm.img` | `Recovery/OOS14_GO/vendor_dlkm.img` | `cef4e85a9e72a18079fd45aec05e96b2044ff67790548fccf464dd97b81ea743` |
| `odm_dlkm.img` | `Recovery/OOS14_GO/odm_dlkm.img` | `3248b6911edea4fa92fe3da64a77ace2c2a05429c46212737c8f6aa527ce7c5b` |

The extracted `lz4` Debian package was downloaded/unpacked only inside the isolated experiment; the attempted package installation did not proceed because sudo authorization was unavailable. No system package installation occurred in Phase 13.

## Confirmed image and kernel evidence

- `boot.img` is Android boot header v4 (header 1584 bytes, 4096-byte page). It contains a 20,414,992-byte kernel at offset 4096 and a 1,650,965-byte generic ramdisk at offset 20,422,656.
- `vendor_boot.img` is vendor boot v4 (header 2128 bytes, page 4096). It contains a 45,249,369-byte vendor ramdisk, a 308,024-byte DTB, and a one-row vendor ramdisk table. The row is type `platform`, with an empty OEM name, offset 0, and size 45,249,369. The inspection tool represents the empty name as `unnamed-00` only for its extraction directory; it does not infer a name from it.
- The image kernel reports release `5.10.198-android12-9-o-gde711a41f199`, matching the saved OOS14 `.640` device baseline. The corresponding preserved kernel source is the previously inventoried `.500` checkout, not a demonstrated exact `.640` source/build manifest.
- The generic ramdisk contains `/init` and Android build properties. The vendor platform ramdisk contains an `/init` symlink, first-stage fstab, Android init/recovery scripts, `ueventd.rc`, SELinux policy, module metadata, and many vendor drivers. Their name collision and intended Android composition must be handled explicitly; vendor init scripts must not be executed as Linux boot policy.
- The platform vendor ramdisk expands to 1,016 CPIO entries. `vendor_dlkm` contains 310 directory entries below `/lib/modules`; `odm_dlkm` has no `/lib/modules` root. Images were inspected read-only without host mounting.

These observations establish artifact contents and format, not that an Android boot image can boot a new native userspace.

## USB diagnostic dependency assessment

The extracted stock configuration confirms `CONFIG_USB_MTU3=m`, `CONFIG_USB_PHY=y`, `CONFIG_USB_GADGET=y`, `CONFIG_USB_CONFIGFS=y`, `CONFIG_USB_CONFIGFS_ACM=y`, `CONFIG_TYPEC=y`, `CONFIG_USB_ROLE_SWITCH=y`, `CONFIG_EXTCON=y`, `CONFIG_MODULES=y`, `CONFIG_MODVERSIONS=y`, and `CONFIG_SECURITY_SELINUX=y`.

Exact-image vendor-ramdisk module evidence identifies `phy-mtk-xsphy.ko`, `mtu3.ko`, `mux_switch.ko`, `tcpc_class.ko`, `tcpc_mt6375.ko`, `extcon-mtk-usb.ko`, plus `pd_dbg_info.ko` and other platform drivers. The first two have no `modinfo` dependency entries in the inspected metadata and are listed in that sequence in stock `modules.load`; `tcpc_mt6375` depends on `tcpc_class` and `pd_dbg_info`; `extcon-mtk-usb` depends on `tcpc_class` (whose dependency metadata includes `pd_dbg_info`). Matching vermagic is observed, but does not prove symbol CRC compatibility, probe success, or correct device-tree wiring. Absolute stock load positions have intentionally been left null in the manifest until the exact platform `modules.load` is captured with line numbers.

The module manifest at [usb-module-dependencies.json](phase13-delivery/manifests/usb-module-dependencies.json) records exact-image platform-ramdisk module hashes, vermagic and dependency edges for the USB/Type-C candidates. The platform `modules.load` order was recovered from the exact extracted platform ramdisk; positions in its captured USB-relevant order are `phy-mtk-xsphy` (3), `mtu3` (5), `mux_switch` (6), `tcpc_class` (9), `tcpc_mt6375` (10), and `extcon-mtk-usb` (11). The separate `AURA_Phase13_USBModulesLoad_20261209.txt` and `AURA_Phase13_USBModuleEdges_20261209.txt` logs are vendor_dlkm-derived and are not used for those positions. Full `modules.softdep`/firmware closure and every transitive dependency artifact hash were not independently captured into Windows-visible evidence; thus this is a mapped candidate closure, not an approved load recipe.

Unclosed hardware dependencies include the selected CPH2411 DTB and overlay; MTU3 and PHY node status; clocks, reset, regulator, pinctrl and role-switch providers; TCPC/extcon requirements; firmware; module symbol CRCs; and actual UDC enumeration. `CONFIG_USB_CONFIGFS_ACM=y` proves the ACM function is compiled in, not that the controller is usable or a gadget may safely be bound. No ACM configfs binding is attempted by the proposed userspace.

## PID 1 and diagnostics design review

The implementation draft is under [phase13-delivery](phase13-delivery/). It comprises static C PID 1, a read-only USB/TTY discovery utility, a one-shot read-only thermal reader, deterministic newc archive creation, a QEMU runner, mock tests, and an acceptance harness.

Design properties in the source:

- PID 1 mounts proc/sys and optional tmpfs/devpts, reports degraded startup on required mount failure, starts an interactive shell only when a console is available, adopts/reaps children and restarts a shell with bounded backoff. It has no reboot or persistent-storage behavior.
- The USB probe discovers tty/UDC names from sysfs and checks matching character devices already exist. It does not create device nodes, load modules, write configfs/sysfs, enable networking, or assume a fixed controller name.
- USB lab mode is opt-in and requires a physical profile, local interactive console, matching `/dev/console` stdin, and an explicit challenge/response. The current code creates a mode-0600 run marker only; it does **not** bind an ACM gadget or write hardware control state. It must not be described as a tested or functioning USB gadget path.
- Thermal reporting reads zone `type` and raw `temp` values once. It does not set thresholds or claim a temperature is safe.
- The archive draft creates explicit basic character nodes and a test-only QEMU serial node, plus static BusyBox links. It includes no vendor modules and does not auto-load modules.
- Test-only environment roots and fault injections need review and execution in the Debian harness before the implementation can be accepted.

The Phase 13 ARM64 C sources compiled and generated initramfs v0.2. Six mock cases, deterministic archive reproduction, three normal QEMU boots and all four QEMU fault-injection cases passed. The corrected final acceptance log records all seven QEMU PASS results; the final archive SHA-256 is e0785c3f9a4bac5e77c2acdeb56e54d74f152c0e4454f6cde6a3ef3d5d1e6dd6. Phase 12 remained byte-identical. See [execution results](../logs/AURA_Phase13_ExecutionResults_20261209.txt) and [final QEMU acceptance](../logs/AURA_Phase13_QEMUAcceptance_v0.2_20261209.txt).

## SELinux and early userspace

Stock `CONFIG_SECURITY_SELINUX=y` is confirmed. Android init source demonstrates that Android init loads policy and re-executes into its intended SELinux context; Android 8+ split policy requires mounted system/vendor policy inputs to be merged. The native PID 1 draft neither loads Android policy nor disables SELinux. Therefore no conclusion is made that stock policy will permit or deny the proposed native userspace in the target boot; the effective early-boot state and kernel-domain transition are unknown for this proposed path.

Sources:

- [AOSP init SELinux implementation](https://android.googlesource.com/platform/system/core/+/HEAD/init/selinux.cpp)
- [AOSP init startup implementation](https://android.googlesource.com/platform/system/core/+/cf4dba5ab315493531fff5a4867698a3659b0526/init/init.cpp)
- [AOSP split SELinux policy documentation](https://source.android.com/docs/security/features/selinux/build)

These AOSP sources explain Android's own policy setup. They do not establish the CPH2411 `.640` kernel's native-init behavior. Disabling or weakening SELinux is not proposed.

## Completion gates and next concrete milestone

Phase 13 mandatory acceptance is complete. The full QEMU run passed normal boot 1-3, required-mount degraded, optional-mount degraded, no-console backoff, and shell-start-failure backoff; the six mock cases and reproducibility assertion also passed. The final archive and logs are copied into the Windows-visible project.

The USB/Type-C metadata closure now includes exact module hashes for phy-mtk-xsphy, mtu3, mux_switch, tcpc_class, tcpc_mt6375, extcon-mtk-usb and its transitive dependency pd_dbg_info. The exact base DTB was decompiled after extracting its single AOSP DT-table entry; USB0, XSPHY, TCPC and extcon relationships are documented in the Phase 14 report. Exact .640 module CRC compatibility, overlay selection, native-init SELinux behavior, OEM AVB signing, and physical behavior remain open.

Phase 14 produced a reproducible, structurally validated, legacy-LZ4 boot v4 image candidate using the exact OTA-manifest-matched .640 kernel. It has no valid GKI/AVB signature and must not be booted or flashed. See [Phase 14 implementation report](AURA_PHASE14_OFFLINE_BOOT_IMAGE_IMPLEMENTATION.md).

The next safe engineering step is to resolve exact kernel/module CRCs and the project-21862 DTBO selection from existing .640 artifacts. No phone interaction or device-changing operation has occurred.
## Evidence files

- [Windows Phase 13 delivery folder](phase13-delivery/) contains the accepted v0.2 archive, checksum manifest, source and harness. Raw build, mock, QEMU acceptance and per-case logs are in ../logs.
- [Stock extraction summary](../logs/AURA_Phase13_StockExtractSummary_20261209.json)
- [Image format inventory](../logs/AURA_Phase13_FormatInventory_20261209.txt)
- [Module metadata](../logs/AURA_Phase13_ModuleMetadata_20261209.txt)
- [Phase 13 execution results and acceptance status](../logs/AURA_Phase13_ExecutionResults_20261209.txt)
- [Init/config inventory](../logs/AURA_Phase13_InitConfigInventory_20261209.txt)
- [DLKM directory inventory](../logs/AURA_Phase13_DLKM_DirectoryInventory_20261209.txt)
- [Firmware preflight](../logs/AURA_Phase13_Preflight_20261209.txt)
- [Local LZ4 acquisition / install attempt](../logs/AURA_Phase13_Install_lz4_20261209.txt)
- [Tool review](../logs/AURA_Phase13_ToolReview_20261209.txt)
- [Vendor boot table probe](../logs/Phase13_TableProbe.txt)

Some saved USB edge/order text files are vendor_dlkm-derived and must not be cited as vendor platform ramdisk ordering. The parser's initial failed extraction is preserved in the isolated workspace; the corrected parser allowed an empty OEM fragment name and succeeded in a separate output directory. No firmware image or source checkout was modified.
