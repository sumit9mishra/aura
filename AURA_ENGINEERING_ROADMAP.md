# AURA engineering roadmap

This roadmap preserves the established milestone history. It does not replace numbered archives or historical reports.

| Order | Workstream | Dependency / completion gate | State |
|---:|---|---|---|
| 1 | v0.5.1 reproducible host + ARM64 build and QEMU acceptance | Use the exact pinned laptop ZIP; actual GCC/AArch64 GCC/QEMU log and hashes required | Owner's Cloud Shell run is active; no result imported here |
| 2 | v0.5.2 proposal compile, unit, fault-injection and full-system acceptance | Compiler `-Werror`; run all eight synthetic cases; inspect serial markers and hashes | Source implemented, unbuilt |
| 3 | Reconcile independent v0.5.1 implementation | Obtain archive matching published expected SHA; diff source and tests; review each proposed change | Blocked: archive absent from inventoried workspace |
| 4 | Exact CPH2411 Linux source and module ABI crosswalk | Identify exact `.640` kernel, DTB/DTBO, vendor modules, module dependencies and symbols/CRCs | Blocked: retained clean OnePlus source is `.500`; incomplete vendor checkout preserved |
| 5 | Thermal, battery and abort safety contract | Map exact sensors and units; freshness semantics; power supply nodes; thresholds from evidence; independent abort behavior | Production policy must remain disabled |
| 6 | USB diagnostic transport | Confirm MTU3/UDC selection, configfs availability, `ttyGS0`, VID/PID policy and host capture | QEMU serial only; physical USB not proven |
| 7 | Boot image composition | Exact v4 header, kernel/DTB/ramdisk ownership, vendor_boot fragments/modules, AVB/LK behavior | Existing candidate images are unsigned/unapproved; no boot attempt |
| 8 | Recovery readiness | Stock `.640` and Magisk `boot_b` images verified; re-entry and USB redetection documented; recovery bounds understood | Prior supervised `boot_b` restorations passed; Fastboot USB re-detection and hard-brick path remain unproven |
| 9 | Supervised native diagnostic boot decision | All offline and exact-device safety gates pass; owner awake; separate explicit device-action decision | NO-GO |
| 10 | PID 1 and USB hardware validation | Observable startup, PING/STATUS/ABORT, bounded failure behavior, Android recovery | Future, after gate 9 |
| 11 | Mobile OS services/UI and separate AURA applications | Native boot/display/input first; separate app identity/data/permissions | Future |
| 12 | Local AURA assistant and controlled app APIs | 12 GB RAM model budget, offline operation, permissions; no root/broker/destructive tools | Android demo exists; native integration future |
| 13 | AURA HackLab and AURA Trade | Separate launchers/settings/data/permissions; defensive lab; NSE/BSE sources | Future |
| 14 | Simulations, paper trading and optional authorized broker link | Historical data provenance, backtests, risk controls; broker integration opt-in | Future; no real orders during development |

## Earliest useful milestone

The earliest measurable native-software milestone is a successful, reproducible v0.5.1 build and QEMU run in the already active owner-controlled Cloud Shell, followed by the v0.5.2 proposal suite in an isolated session. The earliest physical Linux milestone remains blocked by exact `.640` kernel/vendor ABI and device safety evidence; QEMU success alone cannot clear it.

## Work that must not be conflated

- Android/Termux/PRoot or rooted Debian chroot: Android-hosted Linux userspace.
- QEMU: emulated ARM64 behavior under a generic virtual machine.
- Native boot: Linux PID 1 running on the OnePlus boot chain and MT6895 hardware.
- Stock/Magisk boot partition restoration: recovery rehearsal, not AURA boot.
