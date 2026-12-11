# AURA Phase 16 — First Physical Boot Runbook (Prepared, Not Executed)

**Device:** OnePlus 10R CPH2411 / OP5566L1 / MT6895  
**Current recorded baseline:** OOS14.0.0.640(EX01), Android 14, active slot `_b`, bootloader locked, AVB green. These are saved observations, not fresh readings.  
**Status:** Preparation only. No phone interaction, unlock, temporary boot, flash, slot change, reset or partition write has occurred. Phase 16 execution requires a separate explicit approval after review of Phase 15 blockers.

## Gate 0 — Read-only preflight

1. Confirm the phone is still the Indian CPH2411 / OP5566L1 and record the actual software build, kernel release, bootloader lock state, AVB state and active slot. Redact serial/IMEI from shared logs. Use the approved Android read-only diagnostic path only; do not enter bootloader/recovery during this preflight.
2. If the observed build, lock state or slot differs from the recorded baseline, stop and re-audit the firmware set. Do not mix builds or infer the inactive slot is safe.
3. Confirm the device remains bootable into stock Android and record battery level, ambient conditions and current warnings without changing settings.

**No-go:** unexpected model/build, already-unlocked or orange state, damaged stock boot, active update, thermal/battery warning, or any unexplained mismatch.

## Gate 1 — Recovery readiness

1. Rehash the `.640` OTA payload and all selected reconstructed partition images against their saved source manifest. Verify the exact image provenance, not only filenames.
2. Maintain an independent personal data backup. Assume unlocking will erase all user data.
3. Obtain written OnePlus India/authorized-service advice for recovery after a failed custom boot and identify a reachable service center. The retained OTA supports only recovery workflows in which Android/recovery remains functional; it is not a hard-brick recovery kit.
4. Save the exact stock `boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vbmeta_system`, `vbmeta_vendor`, `vendor_dlkm`, and `odm_dlkm` set and hashes together. Do not assume `_a` is a spare slot.

**No-go:** no independent backup, uncertain OTA correspondence, no return-to-stock procedure for the expected failure mode, or no service fallback.

## Gate 2 — Bootloader capability evidence

Before any unlock, obtain exact-model evidence for CPH2411 on `.640` covering OEM unlock eligibility, required setting/account/token/wait, the exact bootloader command, data wipe, warranty/support implications, rollback behavior, and whether `fastboot boot` is supported. The existing research only makes `fastboot flashing unlock` plausible; it is not a verified procedure for this handset/build. `fastboot boot` support and modified v4 image acceptance are unknown.

Entering bootloader/Fastboot mode is itself a physical device operation and is outside Phase 15. A later approved read-only capability check must distinguish bootloader fastboot from Android `fastbootd`; do not issue unlock, boot, flash or erase commands during evidence gathering.

## Gate 3 — Explicit unlock decision (destructive)

Unlock only after all prior gates pass, the user has separately approved it, and the phone displays the expected exact-model confirmation. Treat it as a factory reset. Do not proceed if the screen, command response, model identifier or expected wipe behavior differs from written instructions.

After any separately approved unlock, first boot stock Android and verify calls/data, charging, display/touch, slot state, bootloader state, encryption and recovery entry. Do not immediately boot AURA. Reconfirm that stock remains recoverable and re-evaluate AVB/rollback state.

## Gate 4 — Select the safest boot method

**Preferred only if proven:** non-persistent temporary boot using the exact CPH2411-supported bootloader method, preserving stock partitions. Require explicit approval for the physical boot attempt. A temporary command name from generic fastboot guidance is not sufficient proof.

**Persistent boot write:** remains blocked unless the exact target partition/slot, full matching restoration artifacts, recovery method and AVB policy are verified and the user explicitly approves each write. Never use a generic `fastboot flash` recipe, disable AVB by default, relock a modified chain, or write another slot as a presumed fallback.

## Gate 5 — Candidate and host verification

1. Verify the exact v0.3 candidate SHA-256 in [the Phase 15 manifest](phase15-delivery/phase15-artifact-sha256.txt). Confirm the image is labeled **OFFLINE-ONLY / NOT APPROVED FOR PHYSICAL BOOT** until all signing/acceptance and safety blockers are resolved.
2. Confirm Android boot v4 structure, exact stock kernel component hash, legacy-LZ4 ramdisk, component hashes, alignment and bounded size. Do not reuse the stock GKI signature.
3. Prepare the host serial/USB observation tooling without attaching a broker, granting an unauthenticated privileged shell, changing USB roles, or writing device state.
4. Keep an independent local emergency console/host path where available. USB gadget support is not established; do not rely on USB as the sole recovery channel.

## Gate 6 — First boot observation (future, separately approved)

1. Begin with the native PID 1 and local console path. Do not request display, touch, Wi-Fi, Bluetooth, GUI, AI, camera, GPS or cellular operation in this first experiment.
2. Observe the staged PID 1 markers. Accept only statuses that prove their stated condition. `AURA_SECURITY_UNKNOWN`, `AURA_MODULES_SKIPPED`, `AURA_USB_CONTROLLER_UNKNOWN`, `AURA_USB_GADGET_NOT_BOUND` and `AURA_THERMAL_STATUS=UNKNOWN` are not successes.
3. Do not run `usb-bringup.sh --activate` automatically. Its module CRCs match, but actual probe/role state and SELinux policy remain unverified. Any module insertion or gadget setup requires an explicit hardware-init approval and local operator supervision.
4. Bound the first observation to a short, pre-agreed interval. Stop immediately on bootloop, no expected serial progress, kernel warnings/oops, watchdog resets, unexpected module state, rising/unreadable temperature, battery/charger warning, smoke/odor, or excessive heat. Do not continue troubleshooting by writing sysfs, changing thermal limits, changing charger current, toggling slots or trying alternate DTBOs.

## Gate 7 — Abort and return to stock

Use only the exact return procedure validated for the boot method before the experiment. For temporary boot, this may mean returning to stock through a proven supported reboot path, but that behavior has not been verified for this device. If stock Android/recovery is unavailable or the device enters an unexpected state, stop and use OnePlus/authorized service guidance. Do not improvise a MediaTek download-agent, exploit or cross-model recovery package.

Any rollback OTA or reinstall may erase data; confirm user approval before using it. Never relock a bootloader while modified boot-chain components remain.

## Evidence capture and approval list

For a future approved attempt, preserve serial-redacted baseline output, firmware and candidate hashes, host tool versions, full host/serial logs with timestamps, PID 1 markers, thermal readings (unknown is a stop condition), watchdog observations, duration, cable/power conditions and exact abort/return result.

**Separate explicit approval required for each:** entering bootloader/recovery; changing OEM-unlock settings; unlocking and its factory reset; temporary image boot; any partition flash/erase/restore; changing slots; resetting/wiping; loading hardware modules; creating USB character nodes on-device; writing ConfigFS/sysfs or binding a gadget; any thermal/charger/power-control operation.

Current go/no-go decision: **NO-GO.** Exact bootloader acceptance, a supported temporary boot, physical thermal telemetry, native SELinux behavior, final board/overlay handoff and tested recovery remain unresolved.

## Phase 16.2 execution update — 9 December 2026

The authorized transition for read-only Fastboot identification was completed. Live results: product `k6895v1_64`; bootloader Fastboot, `unlocked=no`, `secure=yes`, current slot `b`, `unlock_ability=false`. The phone was returned to stock Android and confirmed as CPH2411 OOS14 `.640`, locked/green, `_b`. No settings or partitions were changed and no image was booted. The current disposition remains **NO-GO**; the Fastboot entry did not provide separate approval for any destructive or boot action. See [Phase 16.2 results](AURA_PHASE16_2_BOOTLOADER_RESULTS.md) and the [updated decision](AURA_PHASE16_GO_NO_GO.md).
