# CPH2411 native diagnostic boot blockers

## Device/boot chain

Current live read-only state: CPH2411 / OP5566L1, OOS14 `.640`, slot `_b`, Android boot complete, SELinux Enforcing. Prior supervised stock and Magisk `boot_b` restoration passed. This does not prove AURA image acceptance. Current host Fastboot enumeration was empty; do not use it to infer the phone's physical screen.

The retained stock `.640` boot and `vendor_boot` artifacts are hash verified in the earlier boot preparation report. The clean OnePlus kernel source revision is for `.500`, not exact `.640`; an incomplete vendor checkout remains preserved and unmodified. Module ABI/CRC matching and CPH2411 device-tree/provider wiring therefore remain open. Boot v4 split components, vendor ramdisk ordering, DTB/DTBO selection and LK/AVB acceptance must be validated offline against the exact retained `.640` artifacts before any separate physical decision.

## Thermal, power and abort

- Android `thermalservice` reports status 0, but its cached temperatures differ from its separately labeled current HAL section. Neither provides a native Linux safety cutoff or a continuous trace.
- `.640` thermal config is encoded; existing source analysis found Android thermal-service/property/socket dependencies. ODM integers are not certified mC limits.
- Kernel source callback calls may fetch a provider value on each sysfs read, but exact MT6895 provider refresh age, calibration, sensor mapping, sentinel coverage, and safe thresholds are unresolved.
- Android battery telemetry is currently readable, but native power_supply node names/units and usable-vs-full, charging, temperature, and voltage requirements have not been mapped. Do not invent cutoff thresholds.
- The v0.5.2 proposal reports sysfs read duration; it does not prove the underlying sensor sample is fresh. `reboot(RB_POWER_OFF)` may fail on the eventual kernel. The candidate logs a manual fallback and holds fail-closed; the hardware button route is not a tested software recovery mechanism.
- No hardware watchdog is opened and no protection guarantee is claimed.

## USB

QEMU only uses serial. Physical diagnostic USB still requires proof of the exact UDC/controller, MTU3 provider/dependencies, ConfigFS availability, VID/PID policy, `ttyGS0` major/minor exposure, and host-side re-detection. Standard `/dev` static node numbers are generic Linux ABI values; no dynamic gadget node is fabricated when devtmpfs is missing.

## Native init, SELinux and recovery

The initial image currently does not establish the exact OnePlus vendor SELinux handoff or init/property/service dependencies. It intentionally runs a narrow PID1 diagnostic and no shell. Restoration to stock/Magisk `boot_b` was rehearsed, but physical Fastboot USB redetection and a hard-brick/MediaTek service recovery path remain unproven. Existing stock artifacts are prepared rollback, not a guarantee of recovery in every failure mode.

## Gate

Keep production thermal policy disabled. No v0.5.1/v0.5.2 candidate is ready to boot. First complete offline compiler/QEMU acceptance, then the exact `.640` kernel/DT/module/thermal/power/USB/SELinux crosswalk and a recovery re-entry check before a separate awake-owner device-action decision.
