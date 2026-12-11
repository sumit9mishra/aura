# Phase 3 - CPH2411 Device Tree and Linux Driver Research

**Reviewed:** 8 December 2026  
**Device identity from saved OOS14 records:** CPH2411 / OP5566L1, MT6895, board family `k6895v1_64`, project 21862; OOS14 `.640`, 12 GB SKU. No live phone check or hardware write was made in this phase.

## Mainline status and boot dependency

The latest reviewed upstream MT6895 board series is v4 from 1 December 2026. It adds initial MT6895 and Xiaomi `xaga` (Poco X4 GT / Redmi variants) SoC and board descriptions and was tested only far enough to reach a serial initramfs, bring up CPUs/idle/PMUs and read a volume-down key. It is not a CPH2411 port. The series states that its test used a **modified, nonpublic LK** because stock LK expects Android fixup nodes absent from that DT. The bootloader must set `/memory`, add firmware carveouts to `/reserved-memory`, and pass the boot-image command line. This is direct evidence about that xaga DT and test bootloader, not proof that OnePlus LK has identical behavior. It makes CPH2411 boot-fixup compatibility a first-order unknown, not a late packaging detail. ([v4 series](https://lkml.rescloud.iu.edu/2612.0/02720.html))

A 19-patch MT6895 clock-controller series was posted 7 December; it covers major clock and reset blocks, UFS and multimedia controllers, but is a patch series, not evidence that the support is merged or tested on OnePlus. There are still separate power-domain and display dependencies, and the xaga series reports no support for deep vendor SPM/whole-system power states. ([clock series](https://lore-kernel.gnuweeb.org/linux-mediatek/20261207-clk-mt6895-v1-0-50b3bea13c96%40gmail.com/))

## CPH2411 device-tree evidence

Historical local inspection of the OnePlus `.500` branch found:

- `oplus6895_21861.dts`, `oplus6895_21863.dts`, `oplus6895_21861_T0.dts` and `cust_mt6895_pickle_*` includes for camera, thermal, charging, NFC and sensors.
- The `21861` source lists project ID 21862 among supported projects for some board/panel configuration. The `21863` source includes different charging/thermal material. This is shared-family support, not proof that the entire `21861` tree is the CPH2411 boot DTB.
- BOE `nt37701a` and Tianma `ili7838a` display driver alternatives are in vendor source and overlays; Synaptics S3910 appears in selected overlay fragments. Android records show the display operating at 1080 x 2412 and touch input enumeration. The physical panel/controller and selected DTBO overlay for this handset remain unknown.
- The exact `.640` OTA DTBO has 19 entries and a base vendor_boot DTB whose root identifies `mediatek,MT6895`; neither identifies which device overlay LK selects.
- The WSL tree is currently unreadable. These are retained source-inspection findings, not a fresh inspection of checkout contents.

The earlier OOS14 records include both `ro.separate.soft=21862` and a supplemental blank `ro.boot.project_id`; keep those property names distinct. No live property may be inferred from a similarly named property.

## Hardware evidence matrix

| Subsystem | Stock Android evidence | Native Linux status | Main work / blocker |
|---|---|---|---|
| CPU/SoC | MT6895, eight-core A55/A78 family, 12 GB SKU | **Partial mainline SoC work; no CPH2411 port** | board DTS, clock/reset/power-domain and LK fixups; upstream series only proves xaga minimal console |
| Memory/firmware carveouts | Android boots with reserved firmware regions | **Unknown** | exact dynamic LK carveouts and memory map; a wrong reserved-memory description can overlap firmware |
| UFS | Android storage works; UFS firmware/clock images in OTA | **Partial generic support, unvalidated on board** | MT6895 UFS clocks/resets/PHY/regulators, DTS, power sequencing; current clock series only submitted |
| Display | Android 1080 x 2412, 60/90/120 Hz | **Vendor-only driver candidates; no upstream CPH2411 display** | identify active BOE/Tianma panel, DSI timing, mmsys routing/clocks/PMIC/power |
| Touch | Android enumerates `touchpanel`; Synaptics S3910 candidate in source/overlay | **Unverified** | exact controller, bus, firmware, IRQ/reset GPIO, coordinate transforms and suspend |
| GPU | Android Mali kbase stack present | **Unverified / experimental** | G610/MT6895 DRM, power domains, clocks, firmware, memory reservation, Panfrost/Panthor userspace; generic GPU support is insufficient |
| Wi-Fi | MediaTek `wlan_drv_gen4m_6895` and Conninfra modules loaded on stock Android | **Android vendor stack only** | module dependencies, proprietary firmware, calibration, RF frontend, board power and a Linux driver path |
| Bluetooth | `bt_drv_6895` / `btif_drv` and Conninfra Android modules | **Android vendor stack only** | transport, firmware, coexistence, RF calibration and Linux integration |
| Cellular/modem | CCCI modules and modem-related partitions exist; no native test | **No Linux telephony path established** | closed modem firmware, CCCI control plane, RF calibration, IMS/VoLTE and telephony stack |
| GPS/GNSS | Android GPS driver module present | **Android vendor stack only** | firmware, Conninfra/RF/antenna, control interface and userspace |
| Audio | MTK AFE/DSP modules and firmware partitions | **Unknown** | codec/amp/routes, DSP firmware, ASoC machine and mixer/userspace |
| Camera/ISP | Five Android camera HAL devices enumerated; no capture was performed | **Unsupported as a usable Linux feature today** | sensor variant, proprietary ISP/CCU, MTK camera pipeline and libcamera integration |
| USB-C | ADB over USB works under Android | **Partial only** | USB role, PHY, PD/mux, host/gadget and charging policy |
| Battery/charging/thermal | Android battery and thermal services report data | **Telemetry/control unproven** | fuel gauge, charger/charge pumps, Oplus VOOC/PD, thermal trips and cooling maps |
| Sensors | Android sensor service has entries | **Unknown** | exact physical parts, buses, sensor hub firmware/calibration and Linux interfaces |
| Suspend/resume | vendor Android kernel and firmware handle normal Android power | **Minimal CPU idle only on xaga patch; CPH2411 unknown** | MT6895 SPM, modem/GPU/display coordination, wake sources, thermal behavior; deep sleep absent in initial upstream series |
| NPU/video | Android reports NPU temperature; vendor video stack exists | **No usable Linux runtime proven** | firmware, drivers, memory and media framework |

An Android `.ko` loading on `5.10.198-android12-9-*`, Android HAL enumeration or a functioning Android service is not evidence that mainline Linux can drive that subsystem. Proprietary blobs may have Android ABI, vendor kernel symbol and licensing dependencies.

## Confidence labels

- **High:** device identity/build/boot artifacts and Android observations in serial-redacted OOS14 logs; `.640` OTA image hashes; OnePlus branch/commit facts in saved project records.
- **Medium:** source-level display/touch/charge family alternatives and project-21862 support mapping; the cited xaga upstream patch's disclosed boot/test limits.
- **Low / unknown:** exact CPH2411 Linux board DTS, active DTBO, LK fixup schema, matching `.640` config, native wireless/audio/camera/modem/charging/power drivers.

## Sources and local reports

- [MT6895 mainline v4 xaga series and LK requirements](https://lkml.rescloud.iu.edu/2612.0/02720.html)
- [MT6895 clock series](https://lore-kernel.gnuweeb.org/linux-mediatek/20261207-clk-mt6895-v1-0-50b3bea13c96%40gmail.com/)
- [Linux kernel ARM64 LLVM build documentation](https://docs.kernel.org/kbuild/llvm.html)
- [OnePlusOSS CPH2411 kernel source](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895)
- [`AURA_HARDWARE_SUPPORT_MATRIX.md`](AURA_HARDWARE_SUPPORT_MATRIX.md), [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md), [`AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md`](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md), [`context.md`](context.md).
