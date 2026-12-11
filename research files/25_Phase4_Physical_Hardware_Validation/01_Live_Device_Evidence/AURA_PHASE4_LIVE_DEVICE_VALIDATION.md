# AURA Phase 4 — Live Device Validation

**Capture:** 10 December 2026, 06:04:45 UTC; supplemental interface inventory at 06:14:30 UTC. **Method:** read-only ADB shell. Serial and IMEI were not queried or exported.

| Field | Observed value | Assessment |
|---|---|---|
| ADB | `device`; shell UID 2000, `u:r:shell:s0` | Connected at capture; no root |
| Model / product | `CPH2411` / `OP5566L1` | Exact model identity confirmed |
| Board / SoC / project | `k6895v1_64` / MT6895 / 21862 | Matches the retained project-21862 firmware set |
| OS / build | Android 14 / `CPH2411_14.0.0.640(EX01)` | OOS14 `.640` confirmed |
| Kernel | `5.10.198-android12-9-o-gde711a41f199` | Runtime identity confirmed |
| Slot and trust state | `_b`; `flash.locked=0`; vbmeta `unlocked`; verified boot `orange`; verity `enforcing` | Current boot is stock Android on an unlocked/orange device, not the old locked/green snapshot |
| SELinux | `Enforcing` | Current Android state only |
| DT selection | `dtb_idx=0`, `dtbo_idx=0` | Bootloader-reported indices |
| Battery / power | 100%, Full, 24.0 °C; USB online | One point-in-time observation; not a boot acceptance test |
| Thermal HAL | status 0; CPU/GPU 33.315 °C; NPU 33.442 °C; battery 24.0 °C; skin 28.242 °C; PA 29.428 °C | HAL data only; cached CPU/GPU/NPU values disagreed at 62.664 °C |
| Kernel thermal inventory | 51 zones; 11 cooling devices | Names countable; raw zone data denied to shell |
| USB | UDCs `11201000.usb0`, `11211000.usb1`, `dummy_udc.0`; two role switches | Android ADB works; native gadget readiness not demonstrated |
| Crash/watchdog access | `/sys/fs/pstore` denied; watchdog nodes root-only | No attempt to read/open through elevated device access |

Raw evidence: `../../../logs/AURA_Phase4_LiveReadOnly_20261210T060445Z.txt` (SHA-256 `fb340bb9c2190709e2593249ea02ed3180e01593f4ed7233caf9aeda126d6c3c`) and `../../../logs/AURA_Phase4_DeviceInterfaceSupplement_20261210T061430Z.txt` (SHA-256 `7b9c31c48b850b681a382f21dac887139907473c4cd28fd45670a331881ede48`). Watchdog and init-only reads are in `../../../logs/AURA_Phase4_WatchdogInitSELinuxReadOnly_20261210T061810Z.txt`.

The phone was not rebooted, settings were not changed, and no device control interface was written. The `ro.boot.*` values establish the state at capture time, not a guarantee that the device remains connected or unchanged later.
