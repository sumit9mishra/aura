# AURA Phase 4 — Thermal Protection Validation

## Evidence collected

- Android listed 51 thermal zones and 11 cooling devices. Shell UID 2000 could not read `/sys/class/thermal/thermal_zone0/type` or `temp`; Type-C and pstore paths were also denied. No attempt was made to bypass Android permissions.
- Thermal HAL status was 0. Current CPU/GPU and NPU values were about 33 °C; cached CPU/GPU/NPU values were about 62.7 °C. AOSP specifies the HAL's severity threshold contract; these HAL values are not accepted as calibrated raw sensor values or AURA limits.
- Static project-21862 DT analysis maps the selected SoC LVTS provider to `mediatek,mt6895-lvts`; `soc_max` has an emergency critical trip at 116,500 m°C with 2,000 m°C hysteresis. This is a kernel emergency trip, not a normal operating threshold.
- Exact `.640` source and module analysis found the LVTS provider and its prerequisite cross-partition `oplus_project` dependency. Static kernel symbol CRC checks passed. Android reports `soc_temp_lvts`, `board_temp`, `pmic_temp`/thermal support modules loaded, but native probe/sample freshness and trip action remain untested.
- The exact `.640` kernel's `temp_show` synchronously calls each zone provider on every sysfs temperature read, but this does not prove a fresh hardware conversion: providers may return their own cached/fallback sample. `board_temp.ko` contains a 25,000 m°C return branch when its prior-value field is zero; the field meaning and zone mapping remain unresolved.
- Exact `.640` `thermal_core` (SHA-256 `3f89295bfc1170be2b8c3e4605b3ec535468a02c9dea99650ae7a15e10b7f8d1`) is an Android AArch64 PIE, not a standalone Linux guardian. Static analysis shows Android property/MIPC dependencies, an Android thermal HAL socket and accesses to vendor thermal policy files and MediaTek sysfs. The exact decoder/units for encoded `thermal.conf`/`thermal_policy_*.conf` remain unresolved.
- ODM `sys_high_temp_protect_21862.xml` contains integer values 480/460, 510/490, 750, 420 and interval 15; the file does not define units or sensor domain. Do not interpret these as degrees or AURA cutoffs. `sys_thermal_control_config.xml` describes Android gear and CPU/GPU frequency caps, not a raw-sensor trip table. The 21862-path fast-charge config internally declares `PROJECT:=21642`, so it is not accepted as CPH2411 charging policy.
- A separate readable ODM XML references `/sys/class/thermal/thermal_zone26/temp`; the mapping of zone 26 is unknown because runtime zone types are denied. Freshly read file hashes and contents are in `../../../logs/AURA_Phase4_ThermalPolicyContent_20261210T062057Z.txt` (SHA-256 `c608a46da1399d58db43c4f2bca9d653bdd35f41ebf4544ff0a182a8c3f229ff`). Detailed prior exact-image and disassembly evidence: [`AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`](../../03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md).

## Gate result

**G06 BLOCKED; G07 BLOCKED; G08 BLOCKED.** There is no verified five-sensor native map, normal-temperature budget, sample freshness source, or demonstrated independent cutoff/poweroff for AURA. HAL severities, encoded configs, and the 116.5 °C emergency trip cannot be repurposed as AURA thresholds. The published v0.4 production policy intentionally has `board_limits_validated=0` and no sensor entries; its startup path fails closed before launching services.

## Required engineering resolution

Continue the targeted decoder and exact `.640` module/DT zone audit already in progress; determine raw zone types/units and refresh behavior; map LVTS, PMIC, board NTC and battery providers; then test stale/missing/sensor-disagreement cases with mocks. Preserve kernel governors, critical trips and stock cooling bindings. No deliberate heating or thermal-control writes.

Sources: [AOSP thermal mitigation](https://source.android.com/docs/core/power/thermal-mitigation), [Linux thermal sysfs API](https://docs.kernel.org/driver-api/thermal/sysfs-api.html), local [thermal module chain report](../../AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md).
