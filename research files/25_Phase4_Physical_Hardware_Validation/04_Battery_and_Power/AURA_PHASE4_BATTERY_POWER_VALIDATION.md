# AURA Phase 4 — Battery and Power Validation

## Live snapshot

At 06:04:45 UTC, Android reported battery capacity 100%, status `Full`, temperature 240 deci-degrees C (24.0 °C), USB power present, and thermal service online. Supplemental read-only sysfs returned battery capacity 100, temperature 240, status `Full`, and `/sys/class/power_supply/usb/online=1`. The battery/USB state is a single observation, not sustained operation.

The stock Android kernel had MediaTek/Oplus battery and charger modules loaded, including `mt6375_battery`, `mt6375_charger`, `oplus_chg*`, low-battery throttling and Type-C/PD support. This confirms Android's active driver stack, not that a native PID 1 can safely take over charging, PMIC or shutdown services. No charge control, power-supply sysfs write, cable change or power test was performed.

## v0.4 interaction

The production guard requires capacity at or above its configured minimum, battery status `Discharging`, and external power `0`. The observed phone was Full and USB-online, so the guard would refuse startup. That is fail-closed behavior; do not weaken it simply to retain an ADB cable. Phase 5 needs an explicitly reviewed way to supply a diagnostic link without contradicting a validated battery policy, or must define a different independently observable channel.

**Result:** PARTIAL. Android readings are usable as preflight context, but no native battery measurement validation, charging transition behavior, low-battery response, thermal coupling, poweroff or restart has been tested. Continue to require battery telemetry and conservative capacity margin; never rely on charging status alone as thermal protection.

Evidence: `../../../logs/AURA_Phase4_LiveReadOnly_20261210T060445Z.txt`, `../../../logs/AURA_Phase4_DeviceInterfaceSupplement_20261210T061430Z.txt`, and `../../../logs/AURA_Phase28A1_ThermalModuleChain_20261210.json`.
