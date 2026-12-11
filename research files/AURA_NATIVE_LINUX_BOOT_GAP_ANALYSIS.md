# CPH2411 Native Linux Boot Gap Analysis

**Checked:** 8 December 2026  
**Target:** OnePlus 10R CPH2411 / OP5566L1, MT6895, OOS14 `.640`.  
**Scope:** Offline source/image/document analysis. No kernel build, boot attempt, unlock or device write was performed.

## Executive finding

No mainline native Linux port for CPH2411 is established. A native Linux OS is **not boot-ready** on this handset. The current boot chain is locked and AVB green; no OEM signature route for AURA is known and temporary `fastboot boot` support is unknown. The available OnePlus kernel source is an OOS14 `.500` snapshot, not the handset's `.640` kernel, and does not contain the standalone product defconfig/build inputs needed for a reproducible CPH2411 build. The verified `.640` OTA now supplies the exact Android v4 boot/vendor_boot, DTBO, vbmeta, module, vendor/ODM and firmware image references, but those Android artifacts do not provide a Linux device tree, Linux initramfs or Linux driver support.

The **earliest achievable engineering milestone** is offline: assemble an isolated, reproducible CPH2411 kernel+DTB/DTBO+initramfs build from version-aligned sources/configuration and validate its Android v4 container structurally. The nearest current sub-milestone is a source/config/firmware/device-tree gap inventory. An on-device native boot remains blocked until a lawful boot path and recovery plan are independently established and separately authorized.

## Boot chain and image contract

The `.640` target images are Android boot header v4 (`boot.img`) and vendor boot v4 (`vendor_boot.img`), with a separate 19-entry `dtbo.img`. `boot.img` contains a gzip-compressed 5.10.198 kernel and LZ4-framed Android ramdisk; `vendor_boot.img` carries a platform vendor ramdisk, a one-entry vendor ramdisk table and an MT6895 DTB table. The AVB hierarchy has top-level `vbmeta`, delegated boot vbmeta in the boot footer, and separate `vbmeta_system` and `vbmeta_vendor` chains.

A native boot would need all of the following, with CPH2411-specific values proven rather than copied from another `pickle` phone:

- A kernel and exact build configuration, selected CPH2411 board DTB, compatible DTBO overlay(s), modules and kernel command line/bootconfig.
- An accepted Android v4 `boot`/`vendor_boot` packaging arrangement (or another bootloader-supported format), memory reservation and ramdisk placement.
- A Linux initramfs with early init, device nodes, storage/filesystem drivers, firmware paths, mount/root handoff, logging and safe thermal/power defaults. The stock Android ramdisks use Android init/vendor semantics and are not a Linux root filesystem.
- The exact firmware and proprietary runtime dependencies needed for board clocks, PMIC, display, radio, audio and other peripherals.
- A bootloader path that accepts the image. AURA has no known OnePlus signing key or OEM enrollment path; the phone is locked/green. Community Android ROM flashing uses unlocked bootloader writes. Exact CPH2411 temporary boot remains unknown.

AOSP documents the generic boot/vendor_boot containers and DTBO format; it does not document this OnePlus bootloader's Linux behavior.

## Source and board gaps

- The pinned OnePlus `oneplus/mt6895_u_14.0.0_10r` checkout is a clean `.500(EX01)` source snapshot at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`; the running `.640` kernel reports `5.10.198-android12-9-o-gde711a41f199`.
- The checkout lacks standalone `build/build.sh`, `build/build_abi.sh`, root `.config`, and `arch/arm64/configs/mt6895_defconfig`. Packaging makefiles expect external Android/MediaTek build-tree inputs. No build has been attempted, so buildability is **unproven**.
- The separate vendor module checkout already has 9,812 pre-existing status entries, mostly deleted tracked files. It remains preserved and must not be repaired/reset. No source copy or setup is authorized in this phase.
- The extracted `.640` base DTB identifies `mediatek,MT6895`, not a unique CPH2411 product. The device-specific DTBO table has 19 entries; its active choice is not known. Prior source review identifies BOE/Tianma panel alternatives and Synaptics S3910 touch-family entries, but neither the active display/touch hardware nor the exact overlay for this handset is confirmed. The live `ro.boot.project_id` was blank.
- Mainline MT6895 support remains early. The initial device series targets Xiaomi `xaga`, not CPH2411; a clock series was posted 7 December 2026 but is a submission, not proof of merge or OnePlus board enablement. The vendor 5.10 tree is closer to the hardware but coupled to Android/MediaTek interfaces and proprietary modules.

## Hardware support status

| Subsystem | Evidence on stock Android | Native Linux assessment | Main gap |
|---|---|---|---|
| CPU/SoC and memory | MT6895; 12 GB SKU; kernel-visible memory approx. 11.15 GiB | **Partial / early SoC enablement** | CPH2411 DTS, clocks, resets, power domains, reserved memory and board config |
| Boot and storage | Android v4 boot/vendor_boot, DTBO and UFS visible to Android | **Blocked for first boot** | locked AVB, exact image contract, Linux initramfs, kernel/source mismatch, no confirmed temporary boot |
| Display | 1080?2412, Android reports 60/90/120 Hz | **Unverified, high effort** | MTK DRM/display pipeline, panel ID, DSI timings, regulators, reset/backlight, exact DTBO and upstream driver support |
| Touch | Android exposes `touchpanel` input device | **Unverified** | exact controller/firmware, bus, GPIO/IRQ, panel pairing and mainline driver |
| GPU | Mali kbase proprietary module in vendor stack | **Unverified / experimental** | MT6895/G610 DRM, clocks, firmware, memory and userspace integration; generic Panfrost/Panthor support is not enough |
| Wi-Fi | Android vendor WLAN/Conninfra modules exist and match live kernel vermagic | **Android vendor integration only** | vendor modules depend on Oplus/MTK stack; firmware, calibration, RF front-end and power sequencing unresolved |
| Bluetooth | Android BT/Conninfra modules exist and match live kernel vermagic | **Android vendor integration only** | firmware/transport, board routing, coexistence and Linux integration unresolved |
| Audio | MTK DSP/AFE modules and audio DSP image included | **Unverified** | DSP firmware, codec/amp routes, mixer, ASoC machine and userspace stack |
| USB-C | ADB over USB works on Android | **Basic function unknown outside Android** | Type-C/PD/mux/PHY, role switching, USB gadget and host behavior, suspend |
| Battery/charging/thermal | Android services report battery/charging and CPU/GPU/NPU/skin/PA thermal telemetry | **Telemetry not control** | fuel gauge/PMIC, charge pumps, VOOC/USB-PD policy, thermal trips and safe cooling map |
| Sensors | Android sensor service enumerates virtual/activity entries | **Unverified** | exact physical sensor IDs/buses, sensor hub firmware and calibration |
| Cameras/ISP | Camera HAL enumerates five devices; no capture test | **No usable Linux support established** | sensor identities vary; proprietary ISP/CCU firmware and MTK camera pipeline/libcamera integration |
| GPS/GNSS | Android GPS driver module present | **Android vendor stack only** | firmware, Conninfra/RF/antenna and Linux control/NMEA integration |
| Cellular/SIM | MTK CCCI/modem modules and partitions exist; no call/SIM test | **No native telephony support established** | closed modem firmware, CCCI interfaces, RF, IMS/VoLTE, telephony stack and certification |
| Suspend/power | Android power/thermal services operate | **Unverified** | clocks, wake sources, PMIC, modem/GPU/display coordination and safe suspend/resume |

A module appearing in Android `/proc/modules`, an Android HAL device appearing, or an Android capture does not establish a Linux driver or a working hardware feature. Proprietary firmware availability also does not guarantee a Linux-compatible license, loader interface or calibration source.

## Dependency roadmap

| Phase | Deliverable and prerequisite | Exit gate / blocker |
|---|---|---|
| 1. Recovery readiness | Preserve verified OTA, checksums, data backup, exact CPH2411 stock recovery package and written service options | Current OTA is complete for its manifest but not a proven full-device or hard-brick recovery path; rollback floors/service route unknown |
| 2. Kernel build feasibility | In a new isolated workspace, obtain aligned `.640` source/config/toolchain/external build inputs; leave incomplete vendor checkout untouched | Reproducible build and versioned artifact hashes; current `.500` source/input gaps block |
| 3. Board and boot contract | Resolve CPH2411 board IDs, DTB/DTBO selection, memory, boot/vendor_boot v4, modules/firmware, initramfs | Active display/touch/project selection and accepted bootloader format unknown |
| 4. First native boot | Early console/initramfs shell, ideally via a confirmed temporary path after a separate decision | Locked AVB, no OEM signer, no `fastboot boot` proof; no on-device attempt now |
| 5. Display/touch | Enable DSI panel, backlight, touch; then reliable sleep/wake | Exact physical panel/controller/overlay and drivers |
| 6. Hardware enablement | In order: storage/USB, Wi-Fi/BT, battery/thermal/charging, audio, sensors, GNSS; isolate modem/camera work | Most integrations remain Android-only or unknown; do not trade safety for daily-use claims |
| 7. Mobile OS services/UI | Boot management, power, updates, encryption, app sandbox, accessibility, telephony boundary and recovery UX | Requires stable kernel and hardware base |
| 8. AURA AI | Unprivileged assistant API, 1.7B?4B quantized CPU models as first candidates for 12 GB RAM, speech after audio works, explicit permissions | No validated NPU or Linux audio path; no root/destructive/broker execution |
| 9. HackLab | Separate app/package/data/settings; authorized lab scope, controlled tools, audit trail and defensive workflows | Depends on OS isolation and permission service |
| 10. AURA Trade and paper trading | Separate app/data/API; licensed NSE/BSE market/news input, deterministic analytics and paper ledger | Data licensing and provenance; no broker order path |
| 11. Simulation/backtesting | Out-of-sample, costs/slippage, event data and risk limits; run 10,000 trials only where statistical assumptions justify it | Avoid overclaiming predictive accuracy; paper trading only |
| 12. Optional broker integration | Scoped broker API, user confirmation, read-only before any trading capability, independent safeguards | Separate explicit authorization and regulatory/vendor review; no real orders in development |
| 13. Security/final validation | Threat model, boot-chain testing, app permissions, AI tool sandbox, recovery drills, battery/thermal stress and data integrity | Run only with a reviewed test plan after the OS and recovery gates pass |

HackLab and Trade remain independent applications with distinct launchers, icons, UI, settings, permissions and stores. They can share AURA AI and common OS services only through narrow authenticated APIs. AURA AI must remain unprivileged and must not have unrestricted root, broker order or destructive execution rights.

## Recommendation and next concrete milestone

Do not unlock or attempt to boot Linux now. First complete a source/device-tree/firmware dependency map and obtain the exact missing build inputs **without changing existing checkouts**. The next engineering milestone is an offline, reproducible CPH2411 boot artifact build; the current `.500` source and absent config/build inputs make that milestone blocked today. In parallel, obtain a OnePlus India recovery/warranty answer and determine whether an exact full restore method exists. Only after those gates should a separate device-boot decision be reviewed.

## Sources and local records

- [AOSP generic boot](https://source.android.com/docs/core/architecture/partitions/generic-boot), [vendor_boot](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions), [DTBO partitions](https://source.android.com/docs/core/architecture/dto/partitions), [AVB](https://source.android.com/docs/security/features/verifiedboot/verified-boot)
- [Mainline MT6895 initial series](https://lore-kernel.gnuweeb.org/linux-input/20261123-initial-mt6895-v3-3-95c46597e63d%40gmail.com/T/), [7 Dec clock series](https://lore-kernel.gnuweeb.org/all/20261207-clk-mt6895-v1-0-50b3bea13c96%40gmail.com/T/)
- Local evidence: [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md), [`AURA_HARDWARE_SUPPORT_MATRIX.md`](AURA_HARDWARE_SUPPORT_MATRIX.md), [`AURA_RECOVERY_AND_RISK.md`](AURA_RECOVERY_AND_RISK.md), [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md), [`AURA_AI_ASSISTANT_ARCHITECTURE.md`](AURA_AI_ASSISTANT_ARCHITECTURE.md), [`AURA_CYBERSECURITY_ARCHITECTURE.md`](AURA_CYBERSECURITY_ARCHITECTURE.md), [`AURA_TRADING_ARCHITECTURE.md`](AURA_TRADING_ARCHITECTURE.md).
