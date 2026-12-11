# AURA Phase 16.1 — Live Device Preflight

**Date:** 9 December 2026 (Asia/Kolkata)  
**Status:** Read-only ADB preflight completed. Physical boot: NO-GO.  
**Evidence:** [`../logs/AURA_Phase16_1_LivePreflight_20261209.txt`](../logs/AURA_Phase16_1_LivePreflight_20261209.txt), [`../logs/AURA_Phase16_1_ThermalUsbDetail_20261209.txt`](../logs/AURA_Phase16_1_ThermalUsbDetail_20261209.txt)

## Live baseline (confirmed by this run)

ADB connected after the owner approved the USB-debugging prompt. The serial is redacted from the exported log.

| Field | Observed |
|---|---|
| Model / product / board / platform | CPH2411 / OP5566L1 / k6895v1_64 / MT6895 |
| Project ID | `ro.boot.prjname=21862`; other queried project property was blank |
| Build | `CPH2411_14.0.0.640(EX01)`, Android 14 / SDK 34, fingerprint `OnePlus/CPH2411/OP5566L1:14/...:user/release-keys` |
| Security patch / OTA ID | 2024-10-05 / `CPH2411_11.F.36_2360_202409301322` |
| Kernel | `5.10.198-android12-9-o-gde711a41f199` |
| Slot / lock / verified boot | `_b` / locked (`flash.locked=1`, `vbmeta.device_state=locked`) / green, verity enforcing |
| SELinux | Enforcing |
| Battery | 99%, Android battery status 2 (charging), USB-powered; battery service temp 22.4 °C, thermal HAL battery 23.2 °C |
| Thermal service | HAL ready; status 0; current HAL CPU/GPU/NPU 30.787 °C, battery 23.2 °C, skin 26.979 °C, PA 28.247 °C; no fan reported |
| Thermal thresholds | HAL reports CPU/GPU shutdown 117 °C, battery 90 °C, skin 83 °C; these are Android HAL-reported values, not a Linux safety policy |
| Cooling devices | HAL exposes two CPU-frequency, two PA, three transmit-power/PA and one devfreq devices; reported values 0 |
| USB | `mtu3`, `phy_mtk_xsphy`, `extcon_mtk_usb`, `tcpc_mt6375`, `tcpc_class`, `pd_dbg_info`, charging/thermal modules are loaded. UDC nodes `11201000.usb0`, `11211000.usb1`, `dummy_udc.0` and USB role-switch nodes are visible. Gadget ConfigFS path is absent. |

## Eligibility and diagnostic access limits

`ro.oem_unlock_supported` was blank, `sys.oem_unlock_allowed=0`, and the read-only Android global `oem_unlock_allowed` query returned `null`. These do **not** establish a supported or eligible unlock. The OEM unlocking switch was not opened or changed. ADB shell could list thermal-zone/cooling-device class links but reads of their `type`, `temp`, and current-state attributes were denied. `dumpsys thermalservice` and `dumpsys hardware_properties` did provide Android HAL telemetry. `/proc/cmdline`, pstore, and UDC state/function reads were denied. The thermalservice cached CPU/GPU value (69.86 °C) differs from its current HAL reading (~30.8 °C), while `hardware_properties` corroborates ~30.6 °C; preserve the discrepancy and prefer neither as proof of native-Linux calibration.

No Fastboot/recovery mode was entered. There is no read-only confirmation of Fastboot variables, unlock ability in bootloader, `fastboot boot` support, or exact-device image acceptance. The bootloader remains locked/green. No phone state was modified.

## Assessment

The live CPH2411, OOS14 `.640`, MT6895, slot `_b`, locked/green baseline matches the Phase 15 recorded target. Linux-relevant USB/Type-C and thermal/power vendor modules are present in Android, but their presence does not prove they can run with AURA init, DT handoff, native SELinux, thermal policy, or the unsigned boot candidate. Android being healthy and cool now does not satisfy a boot-time temperature-monitoring gate.
