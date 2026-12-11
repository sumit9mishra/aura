# AURA Hardware Compatibility Matrix — OnePlus 10R CPH2411

**Current evidence checkpoint:** 10 December 2026, 05:36 IST read-only ADB snapshot; later ADB inventory found no connected device.  
**Device:** CPH2411 / project 21862 / MT6895; Android 14 `CPH2411_14.0.0.640(EX01)`, kernel `5.10.198-android12-9-o-gde711a41f199`, slot `_b`, bootloader unlocked, Verified Boot orange, dm-verity and SELinux enforcing.  
**Final OS requirement:** native Linux; Android, Termux and container-only Linux do not satisfy the goal.  
**Physical AURA boot:** **NO-GO**.

This matrix is a current synthesis. The prior [`AURA_HARDWARE_SUPPORT_MATRIX.md`](AURA_HARDWARE_SUPPORT_MATRIX.md) remains preserved for its detailed historical stock findings. “Confirmed on Android” never means “supported by native Linux.”

## Device and platform

- Fresh `MemTotal`: 11,689,896 kB; RAM is shared with GPU, firmware reservations, kernel and userspace.
- Read-only ADB confirmed model, board, project, Android build, slot, DTB index 0 and DTBO index 0. The raw sanitized record is `../logs/AURA_Phase28A1_ReadOnlyRefresh_20261210.txt` (SHA-256 `B7D6D5783CD9B52246652F36291C28D7C18B7EE3EA74AB03F3B73ECD8D72C85E`).
- Exact `.640` `vendor.img`, `odm.img`, and `my_product.img` hashes match the retained partition manifest. They use EROFS; local tools refused content parsing. No partition was mounted, extracted, rewritten or modified.

## Hardware and boot readiness

| Component | Confirmed evidence | Native Linux status | Dependency / next validation | Confidence |
|---|---|---|---|---|
| Boot ROM / preloader / LK | Retained firmware includes these components; phone boots stock `.640` with unlocked/orange state | No alternative native boot method has been demonstrated | Determine LK kernel/ramdisk/FDT handoff and supported recovery in a separate gated phase | High on retained artifacts; low on custom path |
| AVB / boot partitions | Current device is unlocked/orange; exact stock boot, vendor_boot, DTBO, vbmeta images are retained and hash-verified in Phase 16 records | Stock-kernel ramdisk replacement is the leading research route, not validated | AVB descriptors, rollback indices, boot image acceptance and tested stock restore | High on present state/artifact identity; low on recovery execution |
| Kernel / SoC | Running 5.10.198; exact stock config and modules are retained. Public OnePlus MT6895 branch is Ace Race Android 12.1 and not proven to match `.640` | Vendor 5.10 is the shortest experimentation route; independent kernel and mainline are longer-term | Exact `.640` source/build provenance, board DTS, clocks/resets and source completeness | High on runtime release; medium/low on source parity |
| DTB / DTBO | ADB reports base index 0 / overlay index 0; retained candidate 00 is project 21862 | Static board sensors and watchdog resources mapped | Final LK fixups, live FDT, panel, memory reservations and peripheral wiring | High on reported index; medium on static mapping |
| Thermal sensors / cooling | Android exposes 51 zones and 11 cooling devices; HAL status 0 at snapshot. Exact selected-FDT thermal module chain is statically mapped; 145 kernel plus 3 cross-module CRCs match | **Blocked**: no raw native sample, freshness or cutoff validation | EROFS vendor policy files, driver refresh semantics, normal limits, governor and poweroff | High on Android snapshot/static ABI; low native |
| Battery / charging | Battery service reported 100%, full, 23.4 °C and USB power | Telemetry may be feasible; safe charging/VOOC not established | Gauge, PMIC/charger drivers, role/PD policy and thermal interlocks | High Android; low native |
| Watchdog / reset | `mtk_wdt` loaded and bound at `1c007000.watchdog`; exact module ABI 29/29 CRCs; device node root-only and unopened | Ownership, active timeout, LK handoff, reset mapping and close behavior unknown | Exact `.640` source or additional safe read-only evidence; mock lifecycle tests | High on module/binding; low on operation |
| UFS / storage | Android mounts system/data; retained firmware includes storage-related partitions | Plausible with vendor stack; no native UFS or A/B test | UFS host/PHY, clocks, encryption/FBE implications and safe rootfs layout | Medium Android; low native |
| USB / Type-C | Android ADB was connected/configured at snapshot; UDC and role-switch entries previously observed | Native ACM/network gadget is untested | MTU3, PHY, TCPC, role switching, gadget config and independent diagnostics | High Android ADB only |
| Display / panel | Stock 1080×2412 display works; retained DT candidates include BOE NT37701A and Tianma ILI7838A alternatives | DRM/DSI path unproven; panel variant not confirmed | Identify active panel and bring up exact clocks, reset, power rails, DSI commands/backlight | High stock; low native |
| Touch | Stock Android exposes a Synaptics S3910 candidate from board research | Native input untested | Exact controller/firmware/GPIO, coordinate mapping, display pairing | Medium static; low native |
| GPU / video | Stock Mali G610 stack is present on Android | Experimental / unverified | DRM/KMS, GPU firmware, userspace, memory carveouts, V4L2 codecs | Medium Android; low native |
| Wi-Fi | Android loads MT6895 WLAN and Conninfra stack | Android-vendor dependent; mainline path unproven | Firmware, calibration, RF front-end, power sequencing, regulatory domain | High Android module presence; low native |
| Bluetooth | Android loads BT/Conninfra modules | Android-vendor dependent; native HCI untested | Transport, firmware, UART, coexistence and BlueZ integration | High Android module presence; low native |
| GNSS | Android lists `gps_drv_dl_v050` and Conninfra modules | Native GNSS unknown | Firmware, antenna/RF, control interface, location service | High Android module presence; low native |
| Audio | Android MTK AFE/DSP stack present | Native routes and output unverified | Codec/machine drivers, DSP firmware, mixer paths, amp, mic/speaker routing | Medium Android; low native |
| Sensors | Android sensor services expose physical/virtual sensors | Native enumeration untested | Exact sensor parts, bus topology, sensor hub firmware and calibration | Medium/low |
| Camera / ISP | Android camera HAL enumerates devices; no capture was performed in this investigation | Not ready for native use | Sensor IDs, lens/ISP/CCU firmware, vendor pipeline and libcamera integration | High enumeration; low native |
| Cellular / SIM | Android modem partitions and CCCI modules are present | Not established for native Linux calling/data | Proprietary modem firmware, CCCI, SIM, IMS/VoLTE, RF and regulatory integration | Medium Android; very low native |
| NPU | Android HAL reports NPU temperature; no NPU inference test was done | Unknown | Runtime/firmware/API and scheduler/thermal support | Low |
| Fingerprint / NFC / haptics | Stock product capabilities only; no safe subsystem validation in this checkpoint | Unknown | Exact parts, secure firmware, calibration, kernel interfaces | Low |

## AURA software feasibility

| Subsystem | Feasibility | Conditions before device integration |
|---|---|---|
| Debian ARM64 + systemd | Generic ARM64 QEMU rootfs previously passed; this is not CPH2411 boot proof | Exact-kernel PID 1/initramfs, storage, cgroups, logging and update/rollback tests |
| Local AI | 12 GB device SKU supports experimenting with one shared quantized model; OS and GPU reservations reduce usable RAM | Benchmark 1–3B Q4/Q5 candidates on the target; thermal-aware scheduling, no privileged model tools |
| Voice | Text-first is feasible; speech depends on audio drivers and model performance | ASR/TTS latency, battery and acoustic testing after audio bring-up |
| AURA HackLab | Knowledge, local file analysis and scoped lab controller can be independent | Per-app process/store/permissions; target authorization; safe tool broker; no public scanning |
| AURA Trade | Charts, paper ledger, backtests and licensed data adapters are software-feasible | Recover exact owner-provided repo path; data licensing/freshness; walk-forward tests; paper-only default |
| AURA Guardian | Deterministic host/control-plane prototype is feasible and partially implemented | Must remain independent of LLM; real service/resource controls and hardware-safe actions require validation |

## Implementation classification

- **Ready for continued offline implementation:** static firmware parsers, inventory tools, host guard and supervisor state model, app/data/API architecture, paper ledger and test harnesses.
- **Requires hardware validation:** thermal freshness and cutoff; watchdog handoff; native USB; panel/touch; charging; UFS; Wi-Fi/BT/GNSS; audio/sensors.
- **Requires vendor integration/proprietary components:** modem/IMS, camera ISP/CCU, some audio DSP paths, charge pumps/VOOC and sensor hub.
- **Deferred until stable native boot:** GUI launcher, full mobile controls, power management, suspend/resume, long-duration thermal/battery testing.

## Evidence and sources

- Current live/host evidence and confidence limits: [`AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md`](AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md), [`AURA_PHASE28A1_ENGINEERING_RESULTS.md`](AURA_PHASE28A1_ENGINEERING_RESULTS.md), [`AURA_RECOVERY_AND_RISK.md`](AURA_RECOVERY_AND_RISK.md).
- [OnePlus 10R specifications](https://www.oneplus.in/10r/specs) identify product-family specifications; handset sales SKU and hardware variant still require device evidence.
- [OnePlusOSS MT6895 kernel](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) is a related Android kernel source, not proven `.640` source parity.
- [AOSP thermal mitigation](https://source.android.com/docs/core/power/thermal-mitigation) and [`TemperatureThreshold.aidl`](https://android.googlesource.com/platform/hardware/interfaces/%2B/623b829fd8d2ea1d9206f7a3aeaa7213959738d6/thermal/aidl/android/hardware/thermal/TemperatureThreshold.aidl) define Android HAL severity semantics; those values are not copied into native Linux limits.
- [AOSP boot image header](https://source.android.com/docs/core/architecture/bootloader/boot-image-header), [DTB images](https://source.android.com/docs/core/architecture/bootloader/dtb-images), and [DTBO selection](https://source.android.com/docs/core/architecture/dto/compile) are reference formats; exact LK behavior still needs device-specific proof.
