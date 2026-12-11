# CPH2411 OOS14 `.640` Thermal Policy and Source Analysis

**Updated:** 10 December 2026  
**Purpose:** determine whether retained `.640` thermal policy and available kernel source can support a native AURA safety policy. All image access was read-only. No hardware controls, watchdog devices, or modules were activated.

## Exact firmware artifacts examined

The retained `vendor.img`, `odm.img`, and `my_product.img` hashes match the partition manifest. A recursive `dump.erofs` inventory found 4,082 vendor entries, 3,975 ODM entries, and 958 my_product entries. The extended selected-config snapshot is `research files/05_SELinux_and_Vendor_Init/erofs_snapshot_20261210_v2/manifest.json` (SHA-256 `b00b085440a4ca45be654f478f90bf36edfcb5be09dc014c7d59dc730139437e`). It contains 278 targeted entries; 271 text files were copied into an isolated evidence tree, while seven compiled SELinux artifacts were recorded as metadata only.

### Vendor thermal service and policy

`vendor/etc/thermal/thermal.conf` is an 839-byte encoded/obfuscated text file (SHA-256 `f609d9ae90cc4e2846f3ae1b8764d3332b0843e8aceb3109adc08d63b0836736`). The adjacent `thermal_policy_00` through `thermal_policy_09` files are similarly encoded. Their numeric values cannot be read as temperatures without the exact decoder and field semantics.

The exact `.640` `vendor/bin/thermal_core` was copied from EROFS to `research files/03_Thermal_and_Power/erofs_binaries_20261210/thermal_core`; it is an AArch64 Android 31 PIE binary, SHA-256 `3f89295bfc1170be2b8c3e4605b3ec535468a02c9dea99650ae7a15e10b7f8d1`. `thermal_intf` was also copied, SHA-256 `7743767fab4620d11dd8388f0f48347c852700c8273ff3e1520f9e371abd5ec7`. Neither binary was executed. `readelf` and string-table inspection show `thermal_core` needs Android `libcutils`, `libutils`, `liblog`, `libifcutils_mtk`, `libmipc`, and `libmtkproperty` in addition to Android runtime libraries. It references `/vendor/etc/thermal/thermal.conf`, `thermal_policy_08.conf`, encrypted-policy handling, Android properties, `/dev/socket/thermal_hal_socket`, thermal-zone and cooling-device sysfs, and MediaTek `/sys/kernel/thermal` interfaces. This confirms the Android daemon is not a standalone Linux thermal service.

The exact `vendor/etc/init/init.thermal_core.rc` defines the Android service and starts it only when `ro.vendor.mtk_thermal_2_0=1`. AURA cannot assume this Android property service, Android linker namespace, MIPC library, or HAL socket exists.

### ODM thermal controls and a project mismatch

The retained ODM contains `etc/temperature_profile/sys_high_temp_protect_21862.xml` (2,431 bytes; SHA-256 `c3e31ba71a48786e4e16ea2609b275d3450ba0abaf3fdf8a35c6575c5f465c1e`) and `sys_thermal_control_config.xml` (127,048 bytes; SHA-256 `be32de0edbc45e58b9f69ee5e0c1cf399d53ca4c69fbf0f7c1ea180547cc0a49`). The project-named high-temperature profile enables protection and shutdown flags and contains integer fields including first-step in/out `480/460`, protect in/out `510/490`, shutdown `750`, camera limit `420`, and update interval `15`. The XML does not define units or sensor domain. These values are recorded as exact configuration integers only; they are not adopted as AURA thresholds or interpreted as Celsius.

The matching ODM path `firmware/fastchg/21862/charging_thermal_config_default.txt` contains `PROJECT:=21642`, and its SHA-256 equals the `21861` file. This internal mismatch means the file cannot be treated as a validated CPH2411 charging-temperature profile. It is not used by AURA.

`sys_thermal_control_config.xml` describes Android thermal gear levels and CPU/GPU frequency caps. It does not provide a directly usable raw-sensor threshold table. Its extensive performance policy still requires the Android service that interprets it.

## Available OnePlus kernel source evidence

The preserved clean source checkout is at commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, dated 20 March 2024. Its commit subject identifies `CPH2411_14.0.0.500(EX01)`, based on MediaTek tag `t-alps-release-s0.mp1.rc-V14.75`. It is an exact-device source lead, but it predates the retained `.640` firmware and is not asserted to be the exact `.640` source. Repository: [OnePlusOSS MT6895 kernel](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895); relevant local source hashes are listed below. The incomplete `oneplus-vendor-mtk-u14` working tree remains untouched.

### LVTS sampling and hardware-trip behavior in the `.500` source

In `drivers/thermal/mediatek/soc_temp_lvts.c`, `soc_temp_lvts_read_temp()` calls `lvts_read_tc_temperature()` or `lvts_read_all_tc_temperature()` on each `get_temp` callback. Those functions read the LVTS measurement registers directly, convert calibrated readings, and update in-memory sensor data. Raw zero is converted to `THERMAL_TEMP_INVALID`. The conversion functions explicitly return milli-degrees Celsius. No sysfs freshness counter or timestamp is implemented in this source. This indicates a synchronous read callback for the `.500` source revision, but does **not** prove the `.640` module behaves identically or establish the selected CPH2411 zone-ID mapping. AURA's production policy remains disabled until those details are exact.

The source also handles a possible LK-initialized controller, reads calibration, enables sensing, and programs hardware reboot trip points. The exact `.640` `soc_temp_lvts.ko` is ABI-compatible with the retained stock kernel from prior static analysis, and the module is present in the stock module set. This does not prove that AURA's replacement PID 1 loads it, that the DT trip is applied under the AURA path, or that emergency poweroff/reboot succeeds.

### Watchdog source behavior and why it remains inactive

The `.500` source `drivers/watchdog/mtk_wdt.c` has `WDT_MIN_TIMEOUT=1`, `WDT_MAX_TIMEOUT=31`, and `nowayout` initialized from `WATCHDOG_NOWAYOUT`. If the watchdog enable bit is already set during probe, `mtk_wdt_init()` marks `WDOG_HW_RUNNING`, calls `mtk_wdt_set_timeout()` and pings the watchdog. Its start callback sets a timeout and enables the mode bit; stop clears the enable bit; restart repeatedly writes the software-reset key. The source advertises magic-close support. These are hardware-affecting semantics, not a safe PID 1 handoff contract.

The exact `.640` stock config file `research files/phase15-delivery/kernel-analysis/stock.config` says `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y`, `CONFIG_WATCHDOG_OPEN_TIMEOUT=0`, and `CONFIG_WATCHDOG_NOWAYOUT` unset. The exact `.640` watchdog module is loaded and bound under stock Android and its imported symbol CRCs matched the stock kernel in earlier audit. The `.500` driver source is still not exact `.640` source, and the live timeout/LK handoff remain unknown. The AURA Linux watchdog backend therefore remains disabled and no `/dev/watchdog0` open or module load is attempted.

## Source hashes and boundaries

Kernel source hashes at the checked commit:

- `drivers/watchdog/mtk_wdt.c`: `7f223188ccfff05373b9ba734d891f4ea0416d5ff9d68241f2dff01f09a75884`
- `drivers/thermal/mediatek/soc_temp_lvts.c`: `9f65439f886e2ee7e756596f29ea19af24fe68eb9ad5dcdf5bd564d6d08c9563`
- `drivers/thermal/mediatek/board_temp.c`: `61d03880064ef9714df03c9d40066e3d44a84f51884cf063d6d8ba74ad42938b`
- `drivers/thermal/mediatek/pmic_temp.c`: `4a3fa49ea669777bf560b8aa3ac97b8a82d8ff34210837602366384889049049`

**Conclusion:** the exact firmware adds useful evidence, but it does not validate a native thermal policy. Vendor policy files are encoded, ODM integer units/domains are unspecified, a charging profile mismatches its project path, and the available device kernel source is for `.500`. Keep all five production guard sensors and thresholds disabled. The next useful offline step is to reconcile the exact `.640` module binaries and selected DT/zone mapping with these source callbacks and locate the policy decoder/consumer. Then document a source-derived driver-read contract and test it without enabling hardware actions. Physical boot remains NO-GO.

## Exact `.640` kernel thermal callback verification — 10 December 2026

The retained stock `boot.img` is 67,108,864 bytes, SHA-256 `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea`. Its boot-v4 kernel component decompresses to a 49,040,972-byte raw AArch64 `Image`, SHA-256 `cf452242142fad72ddc31ed2d4117bd0b4916d44412ab245725f1c1d930779c4`; its embedded version string identifies `5.10.198-android12-9-o-gde711a41f199`.

`vmlinux-to-elf` 1.4.0 recovered 170,351 embedded kernel symbols, including `temp_show`, `thermal_zone_get_temp`, and `of_thermal_get_temp`. The tool warned that its kernel base was guessed by a fallback heuristic. The resulting temporary analysis ELF was therefore independently checked: the first 64 bytes of each of those three functions match exactly once in the original raw stock `Image`. Preserved symbolized analysis ELF: `analysis_artifacts/AURA_CPH2411_OOS14_640_symbolized_kernel.elf`, 57,782,254 bytes, SHA-256 `26f189b8f03d824cae8cfc8344c484acc022b87489f33d3e48427293bda0e599`. It is a symbolized analysis ELF, not an Android boot image.

Tool provenance: [upstream project](https://github.com/marin-m/vmlinux-to-elf), [PyPI 1.4.0 release](https://pypi.org/project/vmlinux-to-elf/1.4.0/). The pure-Python wheel SHA-256 was verified as `e39db53723ae97f8fa45cae3626224212b382fef1318564b20ac3a7355530097`; the only missing runtime dependency installed for this analysis was Peewee 3.19.0, whose wheel matched PyPI SHA-256 `de220b94766e6008c466e00ce4ba5299b9a832117d9eb36d45d0062f3cfd7417`. Both packages were placed only in a temporary `/tmp` target; no global Python packages changed. Verification logs are `logs/AURA_Phase28A1_VmlinuxToElfPackageVerify_20261210T033700Z.txt` and `logs/AURA_Phase28A1_InstallPeeweeForKernelAudit_20261210T034309Z.txt`.

Exact disassembly of the stock `.640` bytes confirms:

- `temp_show` at `ffffffc00908f0b0` calls `thermal_zone_get_temp` for each sysfs `temp` read.
- `thermal_zone_get_temp` reads the zone's `get_temp` operations pointer and calls the provider callback indirectly while holding the zone mutex. The thermal framework therefore invokes a provider synchronously for each `temp_show` call in this build; it is not merely returning a value cached by `temp_show`.
- This does **not** prove that every provider obtains a new hardware sample. Drivers may consume internal cached data, and `board_temp` contains a branch that returns 25,000 m°C when its prior-value field is zero. Provider identity, selected DT mapping, field meaning, hardware sample freshness, and thresholds remain unresolved.
- `of_thermal_get_temp` dispatches to a registered sensor callback; it does not reveal which CPH2411 zones are backed by which provider.

The exact `.640` provider-module audit remains applicable: LVTS reads mapped measurement registers and returns an invalid-temperature sentinel for a zero raw value; PMIC and Realme callbacks use IIO processed readings, with PMIC errors returning the invalid sentinel; board NTC uses ADC/lookup-table conversion and has the 25 °C initial fallback branch. Exact provider module SHA-256 values and disassembly are in `research files/phase28a1-delivery/v04-prototype/artifacts/vendor_dlkm_sensors/` and the Phase 28A.1 audit logs. The available clean CPH2411 kernel source remains `.500`, not `.640`.

Live read-only ADB at the latest refresh confirms OOS14 `.640`, `_b`, unlocked/orange, verity enforcing, SELinux enforcing, USB-powered 100% battery at 22.1 °C. Thermal HAL status was 0 and displayed two value sets; their cache/current labels were not retained in the filtered evidence. Direct shell reads of individual thermal-zone sysfs files were denied in the earlier capture. Neither HAL values nor its severity thresholds are accepted as native AURA safety inputs.

Evidence logs and SHA-256:

- `logs/AURA_Phase28A1_Stock640KallsymsRecovery_20261210T034351Z.txt` — `8ef74580a022efa174a2e6a4ff9d451933bfc2d55436eebbb4fa910c5a5e4634`.
- `logs/AURA_Phase28A1_Stock640ELFReconstruction_20261210T034559Z.txt` — `ba2908c5595557778a72ca211d0a8309ab5e16a5dc7743e20ad509aa1c6aa6ed`.
- `logs/AURA_Phase28A1_Stock640ThermalDisassembly_20261210T034651Z.txt` — `d56ffa1b782be50af8c9c9ca6da38c766dc0f874f1145036e230debe10d2c038`.
- `logs/AURA_Phase28A1_Stock640ELFBytesMatch_20261210T034823Z.txt` — `eb26d6b7c1a44648eaa21d5e19001ecbd3430b677bd8b3a6afd2b48d702e800c`.
- `logs/AURA_Phase28A1_LiveBaselineReadOnly_20261210T041046Z.txt` — `9457d79710c37289dc68e5b20f7f2324dc1f5fc2d92a89a5f45812b3f6db2aad`.

**Updated conclusion:** callback freshness is partly resolved at the thermal-core boundary, but it is not a safe hardware-sampling guarantee. Keep production guard policy disabled. Next resolve the selected DT zone/provider mapping, board fallback semantics, vendor policy decoder/units, and independently safe watchdog/abort behavior. Physical boot remains NO-GO.
