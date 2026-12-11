# AURA Hardware Support Matrix

**Device:** OnePlus 10R CPH2411 / MT6895  
**Latest verified baseline:** OxygenOS `CPH2411_14.0.0.640(EX01)`, Android 14, 10 December 2026 05:36 IST  
**Boot state at that snapshot:** slot `_b`, bootloader unlocked, Verified Boot orange, dm-verity enforcing, SELinux Enforcing; the later ADB device list was empty.  
**Interpretation:** Stock Android evidence does not establish native Linux support.

Statuses: **Confirmed** = direct evidence; **Feasible, unimplemented** = plausible with work; **Experimental** = upstream/driver path immature; **Unknown** = insufficient evidence; **Blocked** = current user/boot-chain constraints prevent the step.

| Subsystem | Stock Android evidence | Native Linux status | Main dependency / blocker | Confidence |
|---|---|---|---|---|
| CPU / SoC | `mt6895`; device reports 12 GB SKU; source is MT6895 Android 5.10 | Experimental early upstream enablement; no CPH2411 board DTS | clocks, resets, power domains, board DT, kernel config | High on Android identity; medium on Linux |
| Boot / AVB | OOS14 `.640`, slot `_b`, unlocked, orange; dm-verity enforcing | Stock-kernel AURA initramfs remains primary experimental route; physical boot NO-GO | No temporary-boot command; thermal, watchdog, SELinux, USB, abort and stock restoration gates remain open | High |
| Memory | `MemTotal` 11,689,896 kB in fresh read-only ADB snapshot | Adequate for minimal OS and one compact shared AI model; shared with GPU/cache | memory reservations, thermal budget, other services and inference overhead | High for current Android snapshot |
| Display | 1080×2412, modes 60/90/120 Hz on Android | Experimental / high effort | MTK DRM pipeline, clock/reset/power, MIPI DSI panel and exact DTBO | High stock; low native |
| Touch | Android exposes `/dev/input/event2` as `touchpanel`, direct input with X/Y axes | Unknown to experimental | exact controller/compatible, firmware, reset GPIOs, panel mapping | High enumeration; low Linux |
| Wi-Fi | setting on; `wlan_drv_gen4m_6895`, Conninfra modules loaded | Unknown; Android vendor stack only evidenced | vendor driver dependencies, firmware, calibration/RF front-end and power sequencing | High module presence; low Linux |
| Bluetooth | setting on; `bt_drv_6895`, `btif_drv`, Conninfra loaded | Unknown; Android vendor stack only evidenced | vendor driver/firmware, UART/transport, coexistence | High module presence; low Linux |
| Audio | OOS14 source/runtime includes MTK audio DSP/AFE modules | Unknown | board audio routes, DSP firmware, codecs, amp, mixer and ASoC machine | Medium |
| USB | Android USB was connected/configured for ADB at 05:36 IST; later ADB device list empty | Basic gadget path plausible; native Linux gadget is untested | Type-C/PD/mux/PHY, role switching, gadget config, suspend and diagnostic fallback | High for Android ADB only |
| UFS / storage | Android mounts encrypted data; `super` and `userdata` symlinks visible | Feasible but not validated on this board | MTK UFS host/PHY/clocks/power; preserve Android data and FBE | Medium |
| Charging | Android battery service reports present/USB powered/charging at capture | Basic telemetry possible; charging control unknown | charger IC/charge pumps, Oplus policy, thermal interlocks, USB-PD/VOOC | Medium |
| Battery / thermal | Battery service: 100%, full, 23.4 °C; 51 thermal zones, 11 cooling devices; HAL status 0. Exact `.640` sensor modules and 145 kernel + 3 provider CRC imports statically matched. | Experimental; AURA policy remains blocked | Raw sample freshness, approved normal limits, Linux governor/cooling, critical poweroff and watchdog handoff | High stock snapshot/static module identity; low native runtime |
| Sensors | Sensor service shows virtual/activity entries; not full sensor-by-sensor test | Unknown | physical sensor identities, I2C/SPI buses, sensor hub firmware and calibration | Low |
| Camera / ISP | camera HAL reports 5 devices; no capture performed; official SKU sensors vary | Unsupported as a usable Linux feature today | board sensor IDs, proprietary ISP/CCU firmware, MTK camera pipeline and libcamera integration | High enumeration; low Linux |
| GPU | Android display active; proprietary Mali kbase module present in vendor stack | Experimental | G610/MT6895 DRM/panthor DT integration, firmware and userspace; no CPH test | Medium |
| Video codec | OOS Android vendor codec stack present | Unknown | MTK VDEC/VENC clocks, firmware, V4L2 drivers and media framework | Low |
| GPS / GNSS | `gps_drv_dl_v050` module loaded on Android | Unknown | GNSS firmware, Conninfra, antenna/RF, NMEA/control interface | High module presence; low Linux |
| Cellular / SIM | MTK CCCI modem modules and modem partitions listed; no SIM/call test | Unsupported/unknown for a daily phone | closed modem firmware, CCCI, RF, IMS/VoLTE, telephony stack and certifications | Medium |
| NPU | Android thermal HAL reports an NPU temperature; no inference test | Unknown | vendor runtime/firmware and Linux driver; thermal reading is not compute proof | Low |
| NFC / fingerprint | No safe feature test in this session | Unknown | exact part, secure firmware, vendor HAL and calibration | Low |

## Evidence files

- [`logs/OOS14_ADB_Baseline_20261208_134617.txt`](logs/OOS14_ADB_Baseline_20261208_134617.txt)
- [`logs/OOS14_ReadOnly_Hardware_Inventory_20261208_135132.txt`](logs/OOS14_ReadOnly_Hardware_Inventory_20261208_135132.txt)
- [`logs/OOS14_Supplemental_ReadOnly_20261208_140959.txt`](logs/OOS14_Supplemental_ReadOnly_20261208_140959.txt)
- Existing WSL notes: `/home/sumit/AURA/logs/10r-dts-inspection.txt`, `overlay_00.dts`, `overlay_04.dts`, `overlay_08.dts`, and `vendor-build-investigation.txt`.
- Machine-readable companion: [`hardware/matrix.csv`](hardware/matrix.csv).

## Board-specific findings

The OOS14 extracted DTBO contains 19 overlays; several contain `chipset-21862="SN100T"` and Synaptics S3910 support. `oplus6895_21861.dts` declares DTS id 21861, includes project 21862 in its supported-project list, and has BOE/Tianma display command-line alternatives. The active overlay and handset physical panel are not identified. Kernel candidates include `oplus21861,boe,nt37701a,cmd` and `oplus21861,tianma,ili7838a,cmd`. Android's current 1080×2412 modes prove only that the stock stack is operating.

The Wi-Fi module depends on eleven MediaTek/Oplus modules; Bluetooth depends on Conninfra/ConnADP/ConnFEM/Oplus project/display notification/BT interface modules. Their vendor firmware filenames are generated at runtime; exact files/revisions/calibration remain unverified. Android being able to load these modules is not evidence they can be used by a mainline kernel. Their OOS14 vermagic matches the live `.640` kernel string, but the checked-in kernel source snapshot is `.500` and the vendor module checkout is incomplete.

Official device specifications list different battery capacities and charging variants. The handset's exact sales SKU must be kept separate from the general CPH2411 family specification; do not infer battery capacity or charge hardware from the family name alone. [OnePlus specifications](https://www.oneplus.in/10r/specs).
