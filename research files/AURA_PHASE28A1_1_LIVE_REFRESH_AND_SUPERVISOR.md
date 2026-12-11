# AURA Phase 28A.1.1 — Live Refresh and Protected Supervisor Prototype

**Date:** 10 December 2026 (IST)  
**Disposition:** Read-only Android baseline refreshed; host supervisor prototype implemented; **physical Linux boot remains NO-GO**.

## Scope and safety

This checkpoint used only read-only ADB `getprop`, `uname`, `getenforce`, `dumpsys`, `/proc` reads and interface-name listings. The phone was not rebooted, rooted, switched to Fastboot/recovery, or changed. No watchdog node was opened; no module was inserted; no sysfs, partition, firmware or Android-data write occurred. Serial and IMEI values were intentionally excluded.

## Fresh device observation

Sanitized evidence: [`AURA_Phase28A1_ReadOnlyRefresh_20261210.txt`](../logs/AURA_Phase28A1_ReadOnlyRefresh_20261210.txt), SHA-256 `B7D6D5783CD9B52246652F36291C28D7C18B7EE3EA74AB03F3B73ECD8D72C85E`.

| Property | Read-only result |
|---|---|
| Model / project / platform | CPH2411 / 21862 / MT6895 |
| Stock OS | `CPH2411_14.0.0.640(EX01)`, Android 14 |
| Kernel | `5.10.198-android12-9-o-gde711a41f199` |
| Slot / boot state | `_b`; bootloader unlocked; Verified Boot `orange`; dm-verity `enforcing`; SELinux `Enforcing` |
| DT selection | DTB index 0; DTBO index 0 |
| Memory | `MemTotal: 11689896 kB` |
| Battery / USB | 100%, full, 23.4 °C; USB powered; Android USB configured for the current ADB session |
| Thermal inventory | 51 zones; 11 cooling devices |
| Watchdog | `mtk_wdt` listed in `/proc/modules`; `watchdog0` points to `mtk-wdt`; `/dev/watchdog0` is root-only and was not opened |
| Crash evidence interfaces | `/sys/fs/pstore` exists with restricted `system:log` directory permissions; `/proc/last_kmsg` is absent |

Android Thermal HAL status was 0 at the capture. Current HAL values were CPU/GPU 31.551 °C, NPU 31.478 °C, battery 23.4 °C, skin 26.743 °C, and power amplifier 27.357 °C. The same service displayed cached CPU/GPU 70.77 °C and NPU 70.448 °C. The HAL listed hot-throttling thresholds CPU/GPU/NPU 85/90/100/117 °C, battery 50/55/59/90 °C, and skin 50/59/61/83 °C.

**Interpretation:** these are Android HAL outputs and severity thresholds, not raw Linux thermal-zone data. AOSP specifies that threshold arrays correspond to throttling severity levels, and returned sensor values may be adjusted to represent severity thresholds or guardbanding instead of physical sensor temperature. The HAL values therefore do not establish raw sensor freshness, native Linux safe operating limits, or an AURA cutoff policy. Do not copy them into v0.4 policy. [AOSP thermal mitigation](https://source.android.com/docs/core/power/thermal-mitigation); [AOSP `TemperatureThreshold.aidl`](https://android.googlesource.com/platform/hardware/interfaces/%2B/623b829fd8d2ea1d9206f7a3aeaa7213959738d6/thermal/aidl/android/hardware/thermal/TemperatureThreshold.aidl).

## Exact `.640` thermal-provider chain

The exact `vendor_dlkm` image is raw ext4; image SHA-256 `cef4e85a9e72a18079fd45aec05e96b2044ff67790548fccf464dd97b81ea743` matches the retained partition manifest. A bounds-checked subset parser inventories its thermal modules and metadata. It refuses unsupported ext4 features; it does not verify the GDT_CSUM group-descriptor checksums, so the existing whole-image hash is the integrity anchor.

| Selected DT provider | Module | `vendor_dlkm` load position | Dependency / result |
|---|---|---:|---|
| `mediatek,mt6895-lvts` | `soc_temp_lvts.ko` | 49 | Imports `get_eng_version` from `oplus_project.ko`; exact cross-partition CRC matches |
| `mediatek,mt6895-board-ntc` | `board_temp.ko` | 53 | 22/22 kernel CRC imports match |
| `mediatek,mt6363-pmic-temp`, `mediatek,mt6368-pmic-temp` | `pmic_temp.ko` | 50 | 23/23 kernel CRC imports match |
| `mediatek,realme-temp` | `realme_temp.ko` | 30 | 15/15 kernel CRC imports match |
| stock load-list provider | `thermal-generic-adc.ko` | 51 | 14/14 kernel CRC imports match; no alias to the four selected provider types above |

Exact `.640` vendor_boot load order is `oplusboot.ko` (87), `buildvariant.ko` (88), `oplus_project.ko` (89), then vendor_dlkm LVTS provider (49) after first-stage/second-stage transition. The combined dep metadata must be honored because vendor_dlkm's `modules.dep` omits the `oplus_project` cross-partition import. Across the eight audited thermal/watchdog modules, 145 kernel imports plus 3 cross-module imports match exact stock CRCs with no unresolved dependency. This is static module identity and ABI evidence only; it does not prove probe success, sample freshness, governor operation, thermal shutdown, or watchdog takeover under AURA.

Evidence: [`AURA_Phase28A1_ThermalModuleChain_20261210.json`](AURA_Phase28A1_ThermalModuleChain_20261210.json), SHA-256 `86F93803990BD910F976969508191DF4B56E41FC5791446A8498DF3ABB2BD5B7`; [`AURA_Phase28A1_vendor_dlkm_ModuleInventory_20261210.json`](AURA_Phase28A1_vendor_dlkm_ModuleInventory_20261210.json), SHA-256 `EF087820B23DF1FD6489CE9EB438A02717C8397896744BBD88F0CA8245AA3085`.

## Working implementation added

Added [`aura_v04_supervisor.py`](phase28a1-delivery/v04-prototype/aura_v04_supervisor.py), a host-testable fail-closed control-plane prototype. It implements a bounded startup deadline, guard checks, explicit service specs, bounded restart counts, required-service failure handling, child termination escalation, optional-service degraded state, bounded diagnostic markers, and no-console/no-shell fallback. Shell executables are explicitly rejected. Shutdown is requested only through an injected action interface; the default backend refuses it. Watchdog methods remain interface-only, and no production launcher or hardware action backend is included.

The prototype does **not** constitute Linux PID 1 or a target initramfs. Tests inject decisions, children, launcher, clock and actions; they do not run host services or touch a device. It has no production process allowlist/signature verification, cgroup/resource enforcement, actual shutdown/reboot, watchdog integration, logging sink, mount setup, SELinux integration or kernel build.

The deterministic test runner [`run_aura_master_tests.py`](phase28a1-delivery/run_aura_master_tests.py) ran 21 Phase 28A.1 tests and 63 v0.4 tests: **84/84 passed**. Log: [`AURA_Phase28A1_MasterMission_TestSuite_20261210.txt`](../logs/AURA_Phase28A1_MasterMission_TestSuite_20261210.txt), SHA-256 `18AF948E6E349940FD50244A5A84D0D5DE76341D7E203942A0F4DCF9027C350D`.

Source hashes:

- `aura_v04_supervisor.py`: `56646D0D84062A38BB021DAE1887CB6C86F58349F447C4AF4831CCC0F9EE2487`
- `test_aura_v04_supervisor.py`: `BE7B3795ECF0400BF7A3654314587D8FFC1A2FB5B80FE1312539739D991C5DF5`
- `run_aura_master_tests.py`: `A2495962176BDEE4B8317347D179684343EFE9272EBFB43CEA4950EB5EDF7F9B`

## Verified firmware partition format and safe inspection boundary

The retained `.640` `vendor.img` (1,071,038,464 bytes), `odm.img` (1,404,383,232 bytes), and `my_product.img` (495,783,936 bytes) each match the exact `partition_manifest.csv` SHA-256. Their superblock magic at byte offset 1024 is EROFS `0xE0F5E1E2`; they are not raw ext4 and not Android sparse files. The current host has no `dump.erofs`, `fsck.erofs`, `mkfs.erofs`, `erofsfuse`, `e2fsck`, or `debugfs` on PATH. The inventory helper detects EROFS and refuses to parse it. No firmware image was extracted, modified or expanded.

The reusable Android sparse reader is implemented and passes 12 synthetic tests, but it is not used for these EROFS partitions. The Android image inventory helper passes 2 synthetic tests; its only behavior on the three images is whole-file hash verification plus a format refusal. The final JSON `AURA_Phase28A1_AndroidThermalPolicyInventory_20261210.json` has SHA-256 `F226840E6CF3E7B81636F5101B507B5137082A9005241DCB0217555A69BE8716`. Whole-image hashes match the manifest: vendor `196171f292e1617e2c9259aa9d30320880188117e31828d86ca30c4244465fef`; odm `5b0e61b9b429b5784d2d776c718cecfb527353634e61bcae0f7db06f430618e4`; my_product `0e8e17144ea9f0c9f1db935faf3afe0466cf581695aa496183c37fabd103aad6`.

An initial inventory-script run stopped before reading the images because its sibling parser import path was missing; that path was fixed and the corrected run recorded the hashes and EROFS format. An initial assumption that these images were sparse/ext4 was disproved by the on-disk magic. A read-only ADB `find`/`ls` inventory of thermal/init/security filenames then returned `no devices/emulators found`; a second `adb devices` check was empty. The captured failed query is preserved in `../logs/AURA_Phase28A1_VendorPolicyInventory_ReadOnly_20261210.txt`, SHA-256 `5CFDE9EBD7805724AFD64BFD261672516929FD27DED3DC765AD13F340FD7C16B`. No device state change was attempted. Exact `/vendor`/`/odm` policy-file contents therefore remain uninspected until ADB reconnects or a verified EROFS reader is available.

The combined host test suite now includes these sparse-format and image-format tests: **98/98 passed**. Latest non-overwriting log: `../logs/AURA_Phase28A1_MasterMission_TestSuite_98_20261210_2.txt`, SHA-256 `C4B4BFFF57A55B96D0B999B3FF7339453A8B229CDC351EDDB5F933F9FBED9051`. The runner now chooses a new suffix when the default log already exists.

## Environment and decision

ADB was located at `C:\platform-tools\adb.exe` and worked. Windows Python 3.13.5 ran the suites. WSL still returns `Wsl/E_ACCESSDENIED`; no access-control bypass was attempted. No ARM64 compiler, QEMU, `mkbootimg` or `dtc` is available on the current PATH or in the checked project root. Thus no AArch64 PID 1, initramfs, boot candidate or QEMU run was produced in this checkpoint.

**Physical boot remains NO-GO.** Open gates: verified raw thermal sample paths/freshness and reviewed CPH2411 policy; verified native thermal and poweroff path; watchdog LK ownership, active state, timeout and reset semantics; production PID 1/action backend; module probe under the target initramfs; SELinux/vendor init; native USB; and demonstrated stock recovery after boot failure. No persistent experimental boot write is part of this research mission.
