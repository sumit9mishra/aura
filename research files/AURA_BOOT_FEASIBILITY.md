# AURA Native Linux Boot Feasibility

**Checked:** 8 December 2026  
**Result:** Native Linux is not boot-ready. The boot path is currently blocked by both source incompleteness and the locked verified-boot policy.

## 1. Live state and partition evidence

Current read-only ADB identifies OxygenOS `CPH2411_14.0.0.640(EX01)`, Android 14, kernel `5.10.198-android12-9-o-gde711a41f199`, active slot `_b`, `flash.locked=1`, `vbmeta.device_state=locked`, and `verifiedbootstate=green`. Encryption is enabled (`file`). The block-name directory exposes A/B `boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vbmeta_system`, `vbmeta_vendor`, plus `super`, `userdata`, `lk_*`, and preloader aliases. Reading partition contents was not attempted; `/proc/partitions` and sysfs size access were previously denied to the unrooted shell.

The partition names support the inference that the device uses MediaTek boot stages, A/B boot images and AVB verification. The exact bootloader execution path and AVB descriptor chain have not been independently extracted. No fastboot boot, slot switch, unlock, flash, or erase command was run.

## 2. Source completeness and buildability

### Device kernel

- WSL path: `/home/sumit/AURA/kernel/oneplus-10r-u14`.
- Branch: `oneplus/mt6895_u_14.0.0_10r`.
- Clean working tree at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`.
- Commit subject identifies `CPH2411_14.0.0.500(EX01)`, not the live `.640` build.
- The source has a generic MTK build configuration, but the standalone `build/build.sh`, `build/build_abi.sh`, root `.config`, and `arch/arm64/configs/mt6895_defconfig` are absent.
- The kernel packaging makefiles expect Android build-tree files such as `device/mediatek/build/core/build_dtbimage.mk` and board/product configuration outside this checkout. Generic DTS Makefiles do not establish the CPH2411 product configuration.

### Vendor modules

- WSL path: `/home/sumit/AURA/kernel/oneplus-vendor-mtk-u14`.
- HEAD `13ad47ca8d7340a4f41abe8a62c962c33f62739d`, a `.500` source snapshot.
- `git status` reports 9,812 changed entries, predominantly tracked deletions. This state existed before this session and is being preserved; no restore/reset/cleanup was attempted.
- A separate full Android product tree, exact `.640` source/config, and reproducible vendor module build inputs have not been established.

**Conclusion:** This is source material, not a presently reproducible standalone CPH2411 `.640` kernel build. A build was not run. Do not “repair” the vendor checkout; if a future build is authorized, acquire/prepare inputs in a separate, new workspace and leave this checkout untouched.

## 3. OOS14 boot artifacts

The user workspace has three large OTA payloads. The official rollback payload in `C:\AURA\Recovery\payload.bin` is 6,481,355,148 bytes and its metadata identifies Android 14 / `CPH2411_14.0.0.640(EX01)`. Existing WSL outputs are split:

| Output path | Present material | Caveat |
|---|---|---|
| `Recovery/OOS14/` | `boot.img` 64 MiB; other image names exist | `vendor_boot.img` and `dtbo.img` are zero-byte placeholders |
| `Recovery/OOS14_GO/` | `vendor_boot.img` 64 MiB, `dtbo.img` 3,006,464 bytes, `vendor_dlkm.img` 55 MiB, `odm_dlkm.img` 340 KiB, vbmeta images and local SHA256 manifest | `boot.img` is absent |

The non-empty Go `vendor_boot.img` begins with `VNDRBOOT`, version 4, page size 4096. The DT table reports 19 entries. The separate 64 MiB `boot.img` begins with `ANDROID!` and the header bytes show version 4; `unpack_bootimg`/`mkbootimg` are not installed, so the full header, kernel, ramdisk, signature and offsets have not yet been parsed with the AOSP tool. A local checksum manifest previously passed for its listed files, which is only an internal consistency check. Before constructing any candidate image, reconcile the images to the exact OTA payload and verify each image/hash and AVB metadata using appropriate read-only tools.

## 4. Device-tree and DTBO requirements

The exact local source supports this caution. `arch/arm64/boot/dts/mediatek/oplus6895_21861.dts` declares `dtsino="21861"`, a `platform_support_project` list containing 21862, and command-line alternatives for BOE `oplus21861_boe_nt37701a_fhd_dsi_cmd_lcm_drv` and Tianma `oplus21861_tianma_ili7838a_fhd_dsi_cmd_lcm_drv`. It includes `oplus_charge_21861.dtsi`; the 21863 variant selects different charge/thermal includes. Existing `logs/overlay_00.dts`, `overlay_04.dts` and `overlay_08.dts` contain `chipset-21862="SN100T"` and `compatible = "synaptics-s3910"` plus BOE/Tianma compatibles. This proves source-level family alternatives, not which overlay, panel or project configuration is active on the handset. A correct CPH2411 tree must select the physical touch/display parts, regulators, GPIOs, clocks, resets, storage, PMIC, radios, sensors and modem reservations. Copying a DTS from Poco X4 GT, Redmi, Oppo or another variant without verifying these mappings risks a non-boot or hardware damage.

OOS14 `wlan_drv_gen4m_6895.ko` has vermagic `5.10.198-android12-9-o-gde711a41f199`, matching the live kernel string, and depends on `oplus_wificapcenter`, `conninfra`, `wmt_chrdev_wifi_connac2`, `connfem`, `mddp`, `ccci_md_all`, `cfg80211`, `oplus_project`, `connadp`, `pmic_lbat_service`, and `emi-mpu`. `bt_drv_6895.ko` has the same vermagic and depends on `conninfra`, `connadp`, `connfem`, `oplus_project`, `mtk_disp_notify`, and `btif_drv`. Both rely on vendor-specific integration; their presence on OOS14 is not a mainline port. Runtime firmware names are generated under `/vendor/firmware/` from chip/revision identifiers; exact runtime revisions and calibration mapping remain unresolved.

The public upstream MT6895 effort targets Xiaomi `xaga` in its initial board series. A 19-patch clock series covering topckgen, GPU, UFS and multimedia clocks was posted 7 December 2026; treat this as submitted work, not evidence of merge or CPH2411 support. [Initial MT6895 series](https://lore-kernel.gnuweeb.org/linux-input/20261123-initial-mt6895-v3-3-95c46597e63d%40gmail.com/T/) · [clock series](https://lore-kernel.gnuweeb.org/all/20261207-clk-mt6895-v1-0-50b3bea13c96%40gmail.com/T/).

## 5. Boot image, initramfs and root filesystem

Android boot v3/v4 separates responsibilities across `boot`, `vendor_boot`, and on some launch configurations `init_boot`; `vendor_boot` can carry the vendor ramdisk and DTB. Exact CPH2411 arrangement must be confirmed by unpacking its own images. [AOSP generic boot](https://source.android.com/docs/core/architecture/partitions/generic-boot?hl=en) · [AOSP vendor_boot](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions).

A native Linux experiment needs, at minimum:

1. A kernel and CPH2411 DTB/DTBO selection that matches the bootloader's expected format and memory reservations.
2. An initramfs with a static/early init, `/dev`, `/proc`, `/sys`, console/logging, kernel modules and required firmware; a verified root handoff strategy; and a read-only-first filesystem policy.
3. Device-specific kernel command line, module loading order, firmware paths, clock/regulator setup, display/input support, storage and thermal policy.
4. An image signed by a key the locked boot chain accepts, or another boot route that is explicitly authorized later. No such OEM AURA signing path is currently known.

Android vendor ramdisks and Android init/HAL services are not a ready-made Linux root filesystem. The native userland must use standard Linux interfaces and replace Android HAL-dependent services. The user's encrypted Android `userdata` should not be treated as an available root filesystem.

## 6. AVB and practical boot gate

The handset reports locked/green. Android Verified Boot forms a trusted chain and includes rollback protection. A generic unsigned kernel/initramfs is not expected to satisfy the OEM trust chain. [AOSP Verified Boot](https://source.android.com/docs/security/features/verifiedboot?authuser=00). The current user instruction forbids unlocking, flashing, partition changes, and unverified boots. Therefore **no first Linux boot can be attempted under the current operating constraints** unless an OEM-approved signing/boot mechanism is found. This is not a request to change those constraints.

For model-specific OEM unlock, custom Android evidence, and the future boot/recovery assessment, see [`AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md`](AURA_CPH2411_BOOTLOADER_AND_CUSTOM_BOOT_RESEARCH.md). That research finds a likely community-supported unlock route, but no official CPH2411 unlock guarantee and no confirmed one-shot `fastboot boot` path.

## 7. Mainline Linux and hardware outlook

Upstream mainline work is a better long-term maintainability route, but currently only early MT6895 SoC support is visible and the initial device target is not this handset. The vendor 5.10 tree is closer to the hardware but is tied to Android/MediaTek build conventions and proprietary modules. Panfrost/Panthor's generic Mali support does not establish the CPH2411 DRM, clock, firmware and memory integration.

Subsystem conclusions are in [`AURA_HARDWARE_SUPPORT_MATRIX.md`](AURA_HARDWARE_SUPPORT_MATRIX.md): CPU/minimal console is the most plausible first low-level target; working touchscreen display, radio, suspend, audio, charging and cellular are much harder and mostly unimplemented/unknown.

## 8. Earliest milestone

- **Available now without device changes:** reconcile and parse the exact OOS14 image set, complete stock Android observations, and produce a CPH2411-specific device-tree/build-input inventory.
- **First code proof after separate build authorization:** build a kernel/initramfs in an isolated fresh work area from complete, version-aligned inputs and inspect/signature-check the artifacts. Do not alter existing checkouts.
- **First native execution:** currently blocked by locked AVB and the no-unlock/no-flash rule. A verified locked-boot path is unknown.

No kernel build, image generation, phone write, partition access, slot change or boot attempt occurred in this investigation.


## 9. Rechecked source details

The exact local source is `arch/arm64/boot/dts/mediatek/oplus6895_21861.dts`: it declares `dtsino="21861"`, lists 21862 among supported projects, and provides BOE `oplus21861_boe_nt37701a_fhd_dsi_cmd_lcm_drv` and Tianma `oplus21861_tianma_ili7838a_fhd_dsi_cmd_lcm_drv` command-line alternatives. It includes `oplus_charge_21861.dtsi`; the 21863 variant has different charge/thermal includes. Existing overlay source includes `chipset-21862="SN100T"` and `compatible = "synaptics-s3910"`. This shows the vendor's family alternatives; it does not identify this handset's active panel/overlay. The `ro.boot.project_id` property was blank in the supplemental live capture, so no live project ID is claimed.

Extracted OOS14 `wlan_drv_gen4m_6895.ko` has vermagic `5.10.198-android12-9-o-gde711a41f199`, matching the live kernel. It depends on `oplus_wificapcenter`, `conninfra`, `wmt_chrdev_wifi_connac2`, `connfem`, `mddp`, `ccci_md_all`, `cfg80211`, `oplus_project`, `connadp`, `pmic_lbat_service`, and `emi-mpu`. `bt_drv_6895.ko` has the same vermagic and depends on `conninfra`, `connadp`, `connfem`, `oplus_project`, `mtk_disp_notify`, and `btif_drv`. Firmware paths are vendor-specific and generated from chip/revision strings; exact filenames/revisions and calibration are unresolved. Android module loadability is not a mainline driver port.
