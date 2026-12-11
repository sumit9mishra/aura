# Phase 3 - Native Linux Development Roadmap

**Reviewed:** 8 December 2026  
**Baseline:** CPH2411 / OP5566L1, MT6895, OOS14.0.0.640(EX01), bootloader locked, AVB green, slot _b in the saved live record.

## Current position

The current project has a strong stock reference: a live OOS14.640 baseline log and an internally hash-verified 42-partition OTA target reconstruction. Kernel and Android boot-image research is substantial. The Android kernel source is only a recorded .500 snapshot; the CPH2411 build config/recipe, DTB and DTBO mapping, Linux initramfs, native driver stack and bootloader handoff are not ready. The laptop is plausibly adequate for incremental kernel work, but WSL access is currently denied and live resource figures are unverified.

Native Linux is not currently boot-ready. There is no approved or known route through the locked OEM trust chain, and no CPH2411 Linux image exists.

## Dependency-based roadmap

| Phase | Deliverable and exit evidence | Depends on | Device state |
|---|---|---|---|
| 0. Preserve baseline and recovery evidence | Keep OOS14.640 logs, OTA and verified target set immutable; write down realistic service recovery limits and data backup needs | Existing records; no device interaction required | Locked stock |
| 1. Restore read-only build environment access | Dated WSL/tool/storage inventory; branch/commit/status for both preserved source trees | WSL becomes accessible | Locked stock |
| 2. Close source and build-input gaps | Verified OnePlus build entry, config, compiler, module dependencies, DT target and source-to-.640 assessment | Phase 1; no source mutation | Locked stock |
| 3. Map CPH2411 board and boot handoff | Exact project-21862 base DTB/overlay, panel/touch variant, LK fixups, memory reservations, kernel arguments and firmware map | Phase 2; read-only source and image parsing | Locked stock |
| 4. Reproduce an Android kernel build off-device | Build log and hashes match documented OnePlus recipe; artifact is inspected but never booted | Phases 1-3; explicit build approval | Locked stock |
| 5. Create a minimal Linux kernel/DT/initramfs package off-device | Linux initramfs shell, selected DTB, verified image layout and complete provenance; no handset validation claimed | Mainline/port decisions, Phases 2-4, driver/config work and explicit build approval | Locked stock |
| 6. Establish a reviewed boot/recovery decision | Written evidence for unlockability, data wipe, Fastboot behavior, image acceptance, restore route, warranty and acceptable risk | Phases 0-5; independent decision by user | No change until separate approval |
| 7. First native Linux boot experiment | Only after a separate explicit approval; start with the lowest-risk validated boot route, with exact artifacts and recovery plan | Phase 6 | Would change trust/boot state; not authorized |
| 8. Display and touchscreen | Panel/overlay identified; DRM/DSI and touch driver, coordinates, input and suspend tested | Phase 7, board DT and upstream/vendor driver work | Experimental Linux |
| 9. Core hardware enablement | UFS, USB role, Wi-Fi/BT, audio, sensors, GPS, battery/charging/thermal, camera/GPU, modem each have driver and test evidence | Phase 8 and subsystem-specific firmware/interfaces | Experimental Linux; risks vary |
| 10. Mobile UI and system services | Linux-native shell, display/input, networking, updates, power manager, permission broker and recovery UX | Stable display/input, storage, power and security design | Experimental Linux |
| 11. AURA AI | Unprivileged local service, quantized CPU model, text then speech, audit log and controlled tool APIs | Usable UI, audio if voice is required, permissions and memory budget | No unrestricted root/tools |
| 12. AURA HackLab and AURA Trade | Separate applications, launchers, permissions, settings and data stores; shared AI through narrow authenticated APIs | OS service/API layer and app-specific requirements | Independent apps |
| 13. Simulation, security and validation | Paper-trading/backtest integrity, market data rights, app security, device power/thermal/stability and recovery tests | AURA Trade and stable OS; no real orders | Paper trading only in development |
| 14. Optional broker integration | Broker-specific authorized API, strong user confirmation, limits and audit trail | Validated Trade app, legal/provider review, explicit authorization | No live orders during development |

## Earliest achievable technical milestone

The earliest meaningful milestone is **a read-only, reproducible inventory of both preserved source trees and the build host, followed by an evidence-backed map from project 21862 to the exact DTB/DTBO and OnePlus kernel build recipe**. It can proceed without unlocking or modifying the phone once WSL access returns.

The first build milestone after that is an **off-device Android kernel reference build** with a recorded config/toolchain/log. This is useful to validate the vendor build recipe, but it is not a native Linux port. A minimal Linux kernel/DT/initramfs package is the next engineering milestone, still without device boot.

## Critical blockers

- WSL currently returns Wsl/E_ACCESSDENIED; current source and host state cannot be verified.
- No verified CPH2411/21862 defconfig, exact OnePlus build entry point, compiler pin or DTB packaging rule is recorded.
- Source snapshot is .500, target phone/images .640.
- Vendor module checkout is incomplete/dirty by design; it must be preserved.
- Exact board DT/DTBO selection, bootloader fixups and reserved-memory map are unknown.
- Mainline MT6895 work is early and uses a different xaga device plus modified test LK.
- Linux-capable display/touch, radio, audio, charging/power and modem paths are not established.
- Locked/green AVB has no known user-signed Linux path; temporary boot is unknown; hard-brick recovery is not verified.
- Any build, package install, source download, system change or handset boot experiment remains behind the user's approval gates.

## Approval boundaries

This roadmap does not authorize a build, package installation, source download, bootloader unlock, root, Fastboot/recovery entry, image boot, flash, wipe, slot change, partition operation or hardware-control sysfs write. The environment inventory script is read-only except for its dated log under the AURA project. Do not place real broker orders; Trade development uses simulations and paper trading.

## Related reports

- [Kernel source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Build-input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
- [CPH2411 device-tree and driver research](AURA_PHASE3_CPH2411_DEVICE_TREE_AND_DRIVER_RESEARCH.md)
- [Native Linux boot architecture](AURA_PHASE3_NATIVE_LINUX_BOOT_ARCHITECTURE.md)
- [Laptop build feasibility](AURA_PHASE3_LAPTOP_BUILD_FEASIBILITY.md)
- [Offline build preparation workflow](AURA_PHASE3_OFFLINE_BUILD_WORKFLOW.md)
- [OOS14.640 boot-image verification](AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md)
- [Hardware support matrix](AURA_HARDWARE_SUPPORT_MATRIX.md)
- [Recovery and risk assessment](AURA_RECOVERY_AND_RISK.md)
