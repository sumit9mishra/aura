# AURA accelerated execution summary — 9 December 2026

Two measurable milestones: CPH2411 bootloader unlocked through its supported command and owner physical confirmation; Debian userspace booted and shut down successfully under full-system ARM64 QEMU.

| Question | Actual result |
|---|---|
| Laptop ready? | Development tools, WSL sudo, ADB/Fastboot and drivers operational. Default Windows token not Administrator; approved elevated reads work. |
| Mobile ready? | Unlocked, authorized ADB, stock .640 boots. Not ready for uncontrolled AURA boot. |
| Owner action remaining? | Finish any Android setup still desired. ADB already works; no new unlock confirmation needed. |
| OEM unlocking enabled? | Live allowed property1 and Fastboot unlock_ability true. Toggle was not modified by assistant. |
| Bootloader unlocked? | YES, Fastboot unlocked=yes and Android locked=0/unlocked/orange. |
| AURA physically booted / AURA PID1 on phone? | NO. |
| Native USB communication? | NO. Stock ADB/Fastboot work. |
| Debian operational? | PASS under full-system QEMU with Bash PID1; systemd PID1 and phone integration untested. |
| Native display/touch/Wi-Fi/Bluetooth? | NOT TESTED. Stock drivers observed; bound panel remains unknown. |
| Partitions modified? | No explicit flash/erase/slot command. Unlock changed persistent lock state and may perform userdata reset; exact erase scope not audited. No critical firmware/calibration writes. |
| Exact final state? | Android .640, boot_completed=1, slot_b, unlocked/orange, ADB authorized; SELinux Enforcing checked after unlock. |
| Recovery? | Working Fastboot/Android and verified stock artifacts retained. Hard-brick/service recovery unverified. |
| Next milestone? | Prepare/test bounded fail-closed native startup and restoration protocol for a minimal boot_b experiment; standard RAM boot rejected as unknown command. |

## Unlock diagnosis
The prior false eligibility was stale. Live gate true. First unlock command timed out after5.236s without state change. Retained OTA-matched LK binary explicitly specifies volume UP/DOWN to confirm and five-second auto-cancel. A coordinated physical volume confirmation succeeded. Do not reuse generic power-button instructions for this LK. Sources: [exact .640 maintainer](https://github.com/Oneplus-10R/releases), [AOSP unlock semantics](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking), and local LK strings/hash evidence.

## Temporary boot experiment
Exact unmodified stock boot.img (64MiB, rehashed) downloaded successfully via fastboot boot; boot operation returned unknown command. No stock kernel was executed from that RAM download. Returned through fastboot reboot and verified stock Android again. This closes standard temporary-boot capability for the observed bootloader; it does not test AURA.

## Independent implementation
New phase25-delivery/full_system_test.py builds a QEMU-only Debian test initramfs with a bounded harness. Corrected archive iteration and BusyBox basename defect. Final full-system test PASS: real emulated ARM64 kernel, Bash PID1, proc/sys/dev mounts, Debian package audit/utilities, process/memory queries, clean powerdown. Input Phase19 tar unchanged. Raw failure and success logs retained; output79,081,858 bytes SHA256764f202053c2a52293cfe96b113ce77dd7c74b0b20c56d378908eeadc77b20a6.

## Continuation
Read context.md section42 first, then Phase22/23/25 reports. Do not re-unlock, repeat RAM boot, re-extract firmware or rebuild accepted archives without a specific need. No phone action is queued. Native v0.3 still lacks demonstrated thermal/abort behavior and SELinux/vendor-init validation; do not flash it simply because the lock is now open. OEM signing is no longer an automatic locked-state blocker; actual custom-image acceptance is unknown. Preserve vendor_boot/DTBO/vbmeta and both slots until a concrete boot_b restoration protocol is reviewed.

All nine requested reports are under research files. Logs are under logs/AURA_Phase21*, Phase22*, Phase23*, Phase25*, Phase26*, Phase27*. User credentials are not recorded.

