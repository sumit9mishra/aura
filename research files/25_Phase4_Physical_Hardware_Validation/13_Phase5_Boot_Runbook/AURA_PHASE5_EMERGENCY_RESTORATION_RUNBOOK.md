# AURA Phase 5 — Emergency Restoration Runbook

**Status:** Evidence and stop procedure only. No restoration has been rehearsed; this is not a validated flash recipe.

## Before any future experiment

Have physical control of the handset and host; verify the exact `.640` OTA-derived stock `boot.img`, `vendor_boot.img`, DTBO and AVB metadata against the retained manifest; maintain a separate data backup; and confirm a device-specific written restore path from OnePlus or a trusted CPH2411 maintainer. Preserve all calibration, identity, modem, preloader, LK and other partitions. Current retained OTA images do not constitute a complete raw-device or hard-brick recovery kit.

## If a candidate does not start

1. Stop further attempts. Do not switch slots or try another candidate.
2. If Android is still running, collect read-only state and return through the already available normal Android path; do not change settings.
3. If the bootloader screen is reachable, record the displayed state and stop. Fastboot entry/return has worked historically, but recovery after an AURA failure is untested. Do not issue a flash, erase, unlock, slot-change or boot command from this runbook.
4. If recovery/bootloader access is lost, do not use Qualcomm EDL/MSM or cross-model MediaTek firmware. Contact OnePlus/authorized service with exact CPH2411 and firmware information. A service restore path is not currently verified.
5. If the device is hot, swelling, physically damaged, or unresponsive, disconnect only if safe and use the manufacturer's service path. The user manual's forced-off sequence applies only to a responsive device and does not restore partitions.

## Artifacts and limits

Exact stock OTA-derived files and hashes are documented in `../../AURA_PHASE16_RECOVERY_VERIFICATION.md`; candidate hash is recorded in the Phase 4 boot-image report. A prior same-device Fastboot record showed a 64 MiB boot-slot size, but it was not freshly read during Phase 4. Do not rely on that old capacity alone. The `fastboot boot` alias was reported as unsupported. A/B fallback is not proven; no EDL/service package or complete raw backup exists.

**Stop condition:** no confirmed model-specific restore means no physical candidate boot. Obtain separate technical review and authorization for any later persistent write/restoration; this document does not itself authorize one.
