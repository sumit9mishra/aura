# Project AURA — Phase 28A.1 Engineering Results

**Date:** 10 December 2026  
**Disposition:** Offline engineering and read-only preflight completed; **NO-GO for a physical AURA image boot or partition write**.  
**Phone state:** Stock OOS14 `.640` on CPH2411, bootloader unlocked/orange, slot `_b`, SELinux Enforcing. No reboot, Fastboot transition, root, module insertion, settings change, boot, or write was performed in this phase.

## What changed technically

1. Read-only live properties resolved the active DTB/DTBO choice. The phone reports `ro.boot.dtb_idx=0` and `ro.boot.dtbo_idx=0`. AOSP defines these as the selected base DTB index and the zero-based DTBO overlay index(es) applied by the bootloader. The retained `.640` DTBO image independently hashes to `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22`, matching the Phase 15 manifest. **Entry 0 is now confirmed as the overlay reported for the current boot**; this supersedes the old “active entry unknown” finding. The final post-LK device tree and any extra LK fixups remain unverified. [AOSP overlay-index definition](https://source.android.com/docs/core/architecture/dto/compile), [AOSP base DTB index](https://source.android.com/docs/core/architecture/bootloader/dtb-images).

2. A new read-only FDT parser re-audits the retained Phase 15 merged DTB candidates and exact stock kernel config. Entry 00—the live-reported entry—contains 42 direct thermal zones. It maps the MT6895 LVTS node (`mediatek,mt6895-lvts`) across sensor indices 0–25: `soc_max`, CPU clusters, GPU, APU, DRAM, SoC and modem zones. Other zones map to the Realme/Oplus temperature provider, three NTC providers, PMIC temperature providers and connectivity. The `soc_max` zone has a `critical` trip at **116,500 m°C (116.5 °C)** with 2,000 m°C hysteresis.

3. The exact stock config sets `CONFIG_THERMAL=y`, `CONFIG_MTK_SOC_THERMAL_LVTS=m`, `CONFIG_MTK_PMIC_THERMAL=m`, `CONFIG_THERMAL_EMERGENCY_POWEROFF_DELAY_MS=100`, and `CONFIG_WATCHDOG=y`. The live Android kernel has `soc_temp_lvts` loaded. Linux thermal-core documentation/source describes a critical trip invoking orderly poweroff and scheduling the configured emergency fallback. This is a **credible, conditional kernel fallback**, not a demonstrated AURA safeguard: the correct module must probe against the final DT, critical trip handling must run, and the platform power-off/restart path must work. None has been tested under AURA. The exact config also has writable thermal trips/emulation enabled; no such node was written.

4. The watchdog is no longer an unidentified node: the retained candidate DTB has `/soc/watchdog@1c007000`, compatible `mediatek,mt6895-wdt`; Android exposes `/sys/class/watchdog/watchdog0` at the corresponding `1c007000.watchdog` platform device and root-only `/dev/watchdog0`. However, the stock config has `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y` and `CONFIG_WATCHDOG_SYSFS` unset. Android shell could not inspect watchdog state/timeout, and the device node was **not opened**. Whether the watchdog is already active, its effective timeout, and how it behaves across this PID 1 handoff remain unknown.

5. Live USB evidence improved the initial diagnostic path: Android reports `RNDIS,adb`, connected and configured; UDC entries `11201000.usb0`, `11211000.usb1`, and `dummy_udc.0`, plus two role-switch entries, are present. `mtu3`, `extcon_mtk_usb`, `tcpc_mt6375`, and charging modules are loaded. UDC state reads are denied to Android shell; `/sys/kernel/config/usb_gadget` is absent and `/config/usb_gadget` is inaccessible. This verifies the Android USB path, **not native Linux gadget enumeration**.

## Live device evidence

- Model `CPH2411`; build `CPH2411_14.0.0.640(EX01)`; Android 14; slot `_b`; `ro.boot.flash.locked=0`; verified boot `orange`; SELinux `Enforcing`.
- Battery service: 100%, status `5` (full), temperature `25.3 °C`.
- Android Thermal HAL: status `0`; current CPU/GPU/NPU about `34.0 °C`, battery `25.3 °C`, skin `29.1 °C`, power amplifier `30.0 °C`. Cached CPU/GPU values are `70.77 °C` and cached NPU `70.448 °C`, so these cached values disagree with the current HAL values. These are Android HAL/service readings, not a native Linux telemetry feed.
- `/sys/class/thermal` lists 51 zones and 11 cooling devices. Direct `type` and `temp` reads were denied for all 51 zones (102 denied reads). The ADB process is `uid=2000(shell)`, SELinux domain `u:r:shell:s0`; the denial is under stock Android policy and does not prove that native root Linux would also be denied.
- `/vendor/lib/modules` lists the stock module set, including `soc_temp_lvts.ko` and thermal, PMIC, USB and charging modules. `modules.load` and `modules.dep` reads are denied to Android shell. The live loaded-module list confirms `soc_temp_lvts`, `thermal_generic_adc`, `thermal_interface`, `oplus_ipa_thermal`, `charger_cooling`, `mtk_battery_oc_throttling`, `mtu3`, and Type-C/charger providers. Exact dependency/order mapping for AURA startup is still open.
- `/sys/fs/pstore` and `/dev/kmsg` exist but are inaccessible to the shell; `/dev/console` is root-only. Do not assume AURA can report a failed early boot over these paths until tested.

## New isolated code and tests

Added under [`phase28a1-delivery`](phase28a1-delivery/):

- [`aura_thermal_preflight.py`](phase28a1-delivery/aura_thermal_preflight.py): strict read-only snapshot gate. Requires distinct configured CPU/GPU/battery/skin files under a specified sysfs root, valid units/readings, per-sensor limits no greater than 80 °C, battery minimum at least 50%, discharging state, and external power offline. Invalid or missing data returns `REFUSE_BOOT`. A passing snapshot is explicitly named `PRECHECK_PASS_ONLY`; it does not provide continuous monitoring, throttling, or cutoff. There is no phone-specific config yet and the tool was not run against the device.
- [`aura_fdt_audit.py`](phase28a1-delivery/aura_fdt_audit.py): read-only FDT parser/auditor for the three retained `.640` merged candidates and `stock.config`; it validates FDT bounds/tokens, resolves sensor phandles, emits hashes and keeps active overlay selection unknown in its static-only output.
- Two unit-test files cover strict thermal preflight behavior, malformed/path-alias cases, synthetic FDT parsing, invalid FDTs, and the real retained DTB candidate bundle.

**Acceptance:** 20/20 Python unit tests pass using Windows Python 3.13.5. The exact final log is [`AURA_Phase28A1_AcceptanceTests_Final_20261210.txt`](../logs/AURA_Phase28A1_AcceptanceTests_Final_20261210.txt), SHA-256 `dbec1d7dcadcf4d3e03c9c0c7c902f9064495889132c149032ceb9619f88d5ce`. Tests validate code and static artifacts; they do not emulate MT6895 thermal, USB, watchdog, SELinux, or boot behavior.

## Evidence and provenance

| Evidence | SHA-256 / result |
|---|---|
| Corrected read-only ADB capture | [`AURA_Phase28A1_ReadOnlyEvidence_Corrected_20261210_030917.txt`](../logs/AURA_Phase28A1_ReadOnlyEvidence_Corrected_20261210_030917.txt), `076ae8cd2e2c76f5d3017f80c6ff4398aeeba7cd66031e46dd027c0f21a3f461` |
| Direct thermal-zone access attempts | [`AURA_Phase28A1_ThermalZones_20261210.txt`](../logs/AURA_Phase28A1_ThermalZones_20261210.txt), 51 zones; 102 permission denials |
| Static DTB/config audit | [`AURA_Phase28A1_DTB_ThermalAudit_Final_20261210.txt`](../logs/AURA_Phase28A1_DTB_ThermalAudit_Final_20261210.txt), SHA-256 `a158f096faa75abd992b4ff76df6d334ded1e0ecdeb43e97948c59ec6032caaf` |
| Phase 15 delivery archive, input only | `929c68f1c9cd28af78a52c5cf10e7c621ef55fa7d9d611a97d51d678a07ed069` |
| Exact `.640` DTBO image, input only | 3,006,464 bytes; `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22` |
| Candidate 00 merged FDT, input from archive | 461,952 bytes; `7f2451434a5de6c6e7366aaa65aff23d8b094c3b6e88b4ce2fb801304cb5c25d` |

The first ADB log `AURA_Phase28A1_ReadOnlyEvidence_20261210_030747.txt` is retained but superseded for compound-loop output: ADB tokenized several remote shell strings, so its loop/module sections are not authoritative. The corrected capture uses direct individual commands and host-side filtering. No transport serial, IMEI, or other private device identifier was written to the corrected capture.

The official OnePlus kernel and MT6895 module repositories currently expose the `oneplus/mt6895_s_12.1_oneplus_ace_race` branch, not an exact `.640` OOS14 source revision. These are useful related-device references, not proof of exact firmware compatibility. The incomplete local vendor-source checkout was not repaired, reset, or modified. WSL Debian launch returned `Wsl/E_ACCESSDENIED`; no security-policy bypass was attempted. Host Python and direct read-only ADB were sufficient for this bounded phase.

## Decision and next measurable milestone

**Offline thermal-source mapping: PARTIAL PASS.** We now have the bootloader-reported entry index, matching retained DTBO hash, selected candidate's LVTS/NTC/PMIC sensor map, a critical SoC trip, and evidence the stock Android kernel loads the LVTS module. **AURA physical boot: NO-GO.** The thermal path is not runtime-validated under AURA; the watchdog handoff and power-off path are unmeasured; shell policy hides raw sensor/module metadata; SELinux/PID 1 behavior is unknown; native USB output is untested; and restoration after a persistent boot failure is not demonstrated. The known `fastboot boot` command previously returned `remote: unknown command`, so no temporary-boot fallback is available.

Next milestone: build an isolated v0.4 startup prototype that uses the now-confirmed entry-00 map, loads only the verified exact `.640` thermal/watchdog/USB module dependency set, starts a bounded thermal monitor and watchdog policy before enabling any console shell, and refuses unsafe/missing data. Exercise it with fault injection and QEMU/mock sysfs; then complete source/ABI, SELinux, power-off, and boot_b restoration reviews. Do not write/boot it until those gates pass. Keep original kernel, DTBO, vendor_boot, recovery payloads, Phase 12–25 artifacts, and prior logs unchanged.

## Technical sources

- [AOSP: verifying DTBO entries via `androidboot.dtbo_idx` / `ro.boot.dtbo_idx`](https://source.android.com/docs/core/architecture/dto/compile)
- [AOSP: `androidboot.dtb_idx` identifies the selected base DTB](https://source.android.com/docs/core/architecture/bootloader/dtb-images)
- [AOSP Thermal HAL and service model](https://source.android.com/docs/core/power/thermal-mitigation)
- [Linux thermal sysfs interface](https://docs.kernel.org/driver-api/thermal/sysfs-api.html)
- [Linux watchdog userspace API](https://docs.kernel.org/watchdog/watchdog-api.html)
- [Linux thermal-core critical-trip fallback configuration](https://code.googlesource.com/linux/torvalds/linux/%2B/b8910630c967ffee582289451ddb5f9f19c26872/drivers/thermal/Kconfig)
- [OnePlusOSS MT6895 kernel source](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895) and [MT6895 vendor modules/device configuration](https://github.com/OnePlusOSS/android_vendor_mediatek_kernel_modules_mt6895) (visible official branch is Android 12/Ace Race, not exact `.640`)
- [Current upstream MediaTek watchdog driver](https://github.com/torvalds/linux/blob/master/drivers/watchdog/mtk_wdt.c) does not yet contain the MT6895 compatible; [MT6895 watchdog/SoC support proposal](https://lists.openwall.net/linux-kernel/2026/11/23/1505) is recent upstream development, not a CPH2411 board port.

## Watchdog module and live-driver follow-up — 10 December 2026

This follow-up supersedes the earlier statement that the stock watchdog driver was unidentified. The exact retained `.640` `vendor_boot.img` was parsed read-only: header v4, 4096-byte page, one ramdisk table entry, Android legacy-LZ4 first-stage ramdisk, 1,017 CPIO entries. Its `modules.dep` lists `mtk_wdt.ko` with no module dependencies, and `modules.load` places it at line 15. The extracted copy is isolated at `phase28a1-delivery/v04-prototype/artifacts/oos14_640_mtk_wdt.ko`; the original OTA/reconstructed image was not modified.

- Module SHA-256: `61903b20a3f8d6024c3ff218c8c63b77de912739b5d17e745b711ab346ee4472`.
- Module ABI: ELF64/AArch64 `__versions` audit matched all 29 imported symbol CRCs to the exact `.640` stock-kernel CRC tables; `vermagic` exactly matches running release `5.10.198-android12-9-o-gde711a41f199`.
- Matching: module aliases include `mediatek,mt6589-wdt`, not the MT6895 string. The selected DT watchdog node carries both `mediatek,mt6895-wdt` and the legacy `mediatek,mt6589-wdt` compatible, so the legacy alias provides a static match path. The module binary also contains reset-controller code; its MT6895 TOPRGU reset behavior is not validated and is a separate safety concern.
- Printable ELF strings/symbols include the watchdog startup log, timeout/nowayout parameter descriptions, `mtk_wdt_set_timeout`, reset-controller registration and TOPRGU reset operations. This confirms code content only; it does not reveal which probe branches execute for the CPH2411 match data.
- Live read-only ADB: `/proc/modules` shows `mtk_wdt` loaded; watchdog class device `watchdog0` maps to platform device `1c007000.watchdog` and driver `/sys/bus/platform/drivers/mtk-wdt`. `/dev/watchdog0` is root-only. Module parameters and timeout sysfs are absent, and reading device `uevent` is denied to the Android shell.
- No watchdog node was opened, no ioctl or write was issued, and no module was inserted. These observations prove driver presence/load/binding, **not** that hardware watchdog ownership, running status, effective timeout, pre-userspace ping or close behavior is safe for AURA.

### Source comparison and exact-source gap

The public OnePlus MT6895 kernel repository currently identifies its visible branch as `oneplus/mt6895_s_12.1_oneplus_ace_race`, not a pinned OOS14 `.640` source revision. No complete local `drivers/watchdog/mtk_wdt.c` for the `.640` binary was found in the preserved workspace; the incomplete vendor source checkout remains untouched. Upstream `mtk_wdt.c` provides a useful comparison: its probe path checks the watchdog enable bit, marks `WDOG_HW_RUNNING` and calls the driver's start routine when hardware is already running; that routine rewrites timeout/mode registers. The Android common 5.10 watchdog core then conditionally pings a reported hardware-running watchdog before userspace opens it. These source paths make early watchdog continuity plausible, but they are **not proof** that the OOS14 `.640` module has the same path or that its active timeout/handoff is safe. The exact binary has only the `mediatek,mt6589-wdt` module alias while the selected DT node contains both `mediatek,mt6895-wdt` and legacy `mediatek,mt6589-wdt`; it binds live through `mtk-wdt`. How the exact binary maps match data/reset-controller behavior therefore still requires its matching source or controlled disassembly. Sources: [OnePlusOSS MT6895 kernel branch](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895), [upstream MediaTek watchdog driver](https://kernel.googlesource.com/pub/scm/linux/kernel/git/torvalds/linux/%2B/4dce97c6c265544342e716e62fd24bbb232590c5/drivers/watchdog/mtk_wdt.c), [Android common 5.10 watchdog core](https://android.googlesource.com/kernel/common/%2B/refs/tags/android12-5.10-2024-05_r8/drivers/watchdog/watchdog_dev.c).

The full vendor_boot inventory is `AURA_Phase28A1_vendor_boot_CPIO_Detailed_20261210.json` (SHA-256 `3D202B5D97DC0B42A24C198615B2015742D9FCCBC3AAAFC1FBBDBA0E4DD8B545`); module ABI evidence is `AURA_Phase28A1_mtk_wdt_ABI_20261210.json` (SHA-256 `4A1AA3CC1F12453DF21179BE318617E23073B35B27D503058319D2E89718DD25`); live capture is `AURA_Phase28A1_WatchdogRuntime_ReadOnly_20261210.txt` (SHA-256 `0E42D2B3921B5547A451CBBB3293620E49404C0F8BBB668F5B086B79A31DAD47`). Combined guard/parser/module suite: **40/40 passed** in 1.222 seconds; log `AURA_Phase28A1_Watchdog_Module_Validation_20261210.txt`, SHA-256 `20AC1ED98B3FC14B7F81447FB5CAC8612287A4080053FEC384C47A7ACCAE3589`.

**Decision remains NO-GO.** The next safe engineering step is source-level audit of the exact `.640` watchdog driver and LK handoff, including reset-controller match data, followed by offline fault modeling. Do not open the live watchdog or treat its stock module ABI match as proof of safe AURA handoff. The earlier filtered module log omitted `mtk_wdt`; the dedicated current log above supersedes that omission.

### FDT parser extension and complete host-suite rerun

The existing `aura_fdt_audit.py` now retains `#reset-cells`, `reset-controller`, `offset`, `mask`, and `mode-*` properties for watchdog and reboot-mode nodes. A regression test verifies the watchdog compatibles/resource and reboot-mode constants in all three preserved DTB candidates. This extends the read-only audit; it makes no firmware or device changes.

- Updated Phase 28A.1 suite: **21/21 passed** in 0.589 s.
- v0.4 prototype suite (guard + vendor_boot/module ABI): **40/40 passed** in 1.269 s.
- All current Phase 28A.1/prototype tests: **61/61 passed**. Raw combined log: `AURA_Phase28A1_AllTests_20261210.txt`, SHA-256 `15E1DE6B8D3CFF287216AE122B5CEE8BECCCE27AE6F4D0F04372C0F75BAD1DCF`.
- Updated static FDT JSON: `AURA_Phase28A1_Selected_FDT_Watchdog_Audit_20261210.json`, SHA-256 `A3DB58E1B3E5C629674618EF20AA80E2A9650540770B8E091B34189817E72C99`.

The exact `.640` driver source is still unavailable in the checked Windows workspace. Do not conflate the public upstream comparison with the exact OnePlus `.640` binary. No QEMU, target PID 1, boot image, watchdog open, or physical boot has been completed.

## Exact thermal-provider modules and cross-partition ABI chain — 10 December 2026

The exact retained `.640` `vendor_dlkm.img` was inspected read-only as raw ext4. Its SHA-256 `cef4e85a9e72a18079fd45aec05e96b2044ff67790548fccf464dd97b81ea743` matches the retained partition manifest. The subset parser validated filesystem bounds/geometry and module contents but **does not verify ext4 group descriptor checksums**; the full image hash anchors the input to the existing manifest.

Entry-00 FDT sensor compatibles now map to exact stock modules and `vendor_dlkm/lib/modules/modules.load` positions:

| DT sensor | Exact stock module | Load position | `modules.dep` | ABI result |
|---|---|---:|---|---|
| `/lvts@10315000`, `mediatek,mt6895-lvts` | `soc_temp_lvts.ko` | 49 | no same-partition dependency; module `.modinfo` declares `oplus_project` | 41 kernel CRC matches + 1 `get_eng_version` match from `oplus_project` |
| `/thermal-ntc1`, `2`, `3`, `mediatek,mt6895-board-ntc` | `board_temp.ko` | 53 | none | 22/22 kernel CRC matches |
| `/mt6363_temp`, `mediatek,mt6363-pmic-temp`; `/mt6368_temp`, `mediatek,mt6368-pmic-temp` | `pmic_temp.ko` | 50 | none | 23/23 kernel CRC matches |
| `/soc/realme_temp`, `mediatek,realme-temp` | `realme_temp.ko` | 30 | none | 15/15 kernel CRC matches |

`thermal-generic-adc.ko` is also in the exact load list at position 51 and matches all 14 imported kernel CRCs. It has no alias matching the listed entry-00 sensor providers, so it is recorded as an available stock module, not claimed necessary for these four DT provider types.

The LVTS module's only non-kernel import is an explicit cross-partition dependency. Exact `.640` `vendor_boot` `modules.load` orders `oplusboot.ko` at 87, `buildvariant.ko` at 88, then `oplus_project.ko` at 89. Its `modules.dep` says `oplus_project` depends on the first two. The exact CRCs validate the chain: `oplus_project` provides `get_eng_version` (`0x32c694dc`) to `soc_temp_lvts`; `oplusboot` provides `serial_no` (`0xbed0f51f`) and `buildvariant` provides `build_variant` (`0x7b592b8d`) to `oplus_project`. The vendor_dlkm `modules.dep` line for `soc_temp_lvts` is empty despite `.modinfo depends=oplus_project`; a new initramfs must explicitly ensure the vendor_boot providers are loaded before LVTS, rather than relying on that file alone.

Across the eight audited modules, **145 kernel imports and 3 cross-module imports resolve with exact `.640` CRCs; no unresolved imports, CRC mismatches, or missing declared prerequisites remain**. This closes the static identity/dependency/ABI mapping for these sensor providers. It does not show that the modules probe under AURA, deliver fresh samples, preserve throttling, trigger a critical trip, or power the device off.

Evidence: `AURA_Phase28A1_ThermalModuleChain_20261210.json`; its SHA-256 is recorded in the master context after final manifest generation. `AURA_Phase28A1_vendor_dlkm_ModuleInventory_20261210.json` inventories the exact ext4 module list. Isolated stock module copies are under `phase28a1-delivery/v04-prototype/artifacts/vendor_dlkm_sensors/`; original firmware images remain unchanged.

Final full host suite: **66/66 passed** (21 Phase 28A.1 static/preflight tests and 45 v0.4 parser/ABI/guard tests). Log `AURA_Phase28A1_AllTests_Final_20261210.txt`, SHA-256 `BCFEDC8D18829A515975A6E4F47393F1989CC969C310552B367C1498F580A00B`. Tests validate parsers, policies, static firmware and CRCs only; no physical Linux boot or QEMU was performed.
