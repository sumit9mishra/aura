# Project AURA — Phase 15 Physical Boot Enablement

**Date:** 9 December 2026  
**Status:** Host-side Phase 15 investigation and v0.3 offline build complete. **Physical boot readiness: BLOCKED / NOT APPROVED.**  
**Scope:** exact `.640` OTA artifacts, preserved source and research, offline reconstruction, code, QEMU and mock testing. No phone, ADB, Fastboot, unlock, root, flash, slot, reset, partition or hardware-control operation was performed.

## Executive result

Phase 15 closed the exact `.640` kernel ABI uncertainty for the selected USB/Type-C stack and added a guarded, read-only-first USB diagnostic path. It also prepared an isolated v0.3 initramfs and boot-v4 candidate with truthful PID 1 stage markers. The stock `.640` kernel bytes are unchanged. Reproducible build, CRC comparison, mock tests, the full Phase 13 QEMU regression set, and a bounded generic ARM64 QEMU boot of the final legacy-LZ4 v0.3 initramfs passed.

This is **not** a successful OnePlus boot. Candidate v0.3 has no original GKI boot signature and no OEM AVB authorization. The current recorded bootloader is locked/green, and the candidate must remain offline-only. CPH2411 LK overlay selection, native SELinux policy behavior, physical thermal telemetry, exact-device temporary boot support and tested recovery remain open.

## Phase 14 source/artifact verification

The Phase 14 candidate hash was freshly checked and matches `77d7e5d3d979dce75c634103dd104ed55588d4452126a9a1c772a2238b2e5cb0` (23,617,536 bytes). Its documented stock boot/vendor_boot/DTBO source hashes remain those in the Phase 14 manifest and report. Phase 12 and Phase 13 accepted outputs were used as immutable inputs; the Phase 13 regression ran in an isolated copy.

| Artifact | Final v0.3 result |
|---|---|
| Deterministic gzip initramfs | 2,270,618 bytes; SHA-256 `f1054440da3bea03e7798b910c1842d542f3162228c090828916536ddbdb3046` |
| Stock legacy-LZ4 initramfs | 3,199,288 bytes; SHA-256 `62b9dcb9a8ae37c8732a50a86dff98e6ebe9960a62bbabd624c8c257991c0655` |
| Exact compressed stock kernel component | SHA-256 `ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f` |
| Offline Android boot v4 candidate | SHA-256 `1b99d20ce489053e0edb30c74c29feef732889c6e903bfddf7fa577b6fb72ba4`; two independent builds byte-identical |
| Image header | v4, page size 4096, exact stock kernel 20,414,992 bytes, final LZ4 ramdisk 3,199,288 bytes, Android OS header 12.0.0 / patch 2024-10 |
| Image signature | boot signature size 0; no OEM GKI signature or AVB authorization |

The candidate parses through the AOSP unpacker, preserves the exact stock kernel component, round-trips the LZ4 ramdisk and is 4096-aligned and below the verified 67,108,864-byte boot image target. Size/structure are not boot acceptance. Candidate status: **OFFLINE-ONLY / NOT APPROVED FOR PHYSICAL BOOT**.

## Kernel symbols and exact module CRCs

`vmlinux-to-elf` 1.4.0 recovered 170,351 kallsyms entries from the exact OTA-verified stock ARM64 `Image`. The image embeds `IKCONFIG`; `CONFIG_KALLSYMS_ALL=y`, `CONFIG_MODVERSIONS=y`, and `CONFIG_MODULE_REL_CRCS` is unset. PREL32 export-name records decoded into 6,071 regular plus 8,331 GPL exports; corresponding raw CRC tables have matching entry counts. The tool warned that its kernel base address is heuristic; parser checks table bounds/name pointers and uses exact module imports as independent validation.

`modprobe --dump-modversions` decoded the exact vendor module imports. Provider module CRCs were read from `__crc_*` absolute ELF symbols in exact `pd_dbg_info.ko` and `tcpc_class.ko`. All **495/495** imports match; no mismatches, missing symbols, unrecoverable CRCs or unverified providers remain for the selected seven modules. See [kernel ABI report](AURA_PHASE15_KERNEL_ABI_VALIDATION.md) and the generated CSVs under `phase15-delivery`.

## USB and Type-C closure

Exact `.640` embedded config has built-in USB gadget, ConfigFS, ACM function, Type-C, role-switch and extcon frameworks; MTU3 is modular. The exact vendor platform ramdisk contains the XSPHY, MTU3, mux, TCPC class/MT6375, extcon and PD debug modules. Their hashes, `modules.load` positions, `modules.dep` edges and 495 CRC imports are recorded in [USB bring-up report](AURA_PHASE15_USB_BRINGUP.md).

The candidate order is `phy-mtk-xsphy` → `mtu3` → `mux_switch` → `pd_dbg_info` → `tcpc_class` → `tcpc_mt6375` → `extcon-mtk-usb`. AURA v0.3 includes `usb-bringup.sh`: read-only `--plan`/`--probe` by default; `--preflight` verifies all seven file hashes and ABI rows; hardware loading is explicit, root-gated, kernel-release-gated and time-bounded. It never creates a gadget or exposes a shell. USB mock tests passed. No OnePlus modules were loaded in WSL/QEMU and no physical UDC was tested.

## Device-tree and DTBO result

Offline `dtc`/`fdtoverlay` composition of entries 00, 04 and 08 against the exact generic MT6895 base DTB succeeded for all three. The entries all contain project-21862 support mappings via the 21861 support directory, S3910 touch data and BOE/Tianma panel alternatives, but their IDs/custom fields differ. The actual LK-selected overlay, fixups and panel remain unknown.

**Answer:** retaining stock LK, vendor_boot and DTBO should leave the stock overlay-selection mechanism in control if the changed boot image is accepted; this is a strong architectural inference, not device-specific proof. AURA should not manually select 00/04/08. See [DTBO assessment](AURA_PHASE15_DTBO_SELECTION.md).

## PID 1, SELinux and Android ramdisk composition

v0.3 PID 1 now reports `AURA_FILESYSTEM_READY` only after proc/sys mounts succeed, emits `AURA_DEGRADED_MODE` on required filesystem failure, labels security/modules/USB/thermal as unknown or skipped, and reports `AURA_DIAGNOSTIC_READY` only after the local console is tested open. Unknown conditions are not called ready. Existing child reaping and bounded shell restart behavior passed QEMU regression.

AOSP vendor_boot semantics place vendor ramdisk content before the generic ramdisk; the generic AURA `/init` is expected to take precedence over the vendor `/init` link. That composition was not reproduced with OnePlus LK. Stock kernel SELinux is enabled. The AURA PID 1 does not load Android split policy, does not disable SELinux and does not claim a permissive state. Without the Android policy/loading chain, access to devices/modules may be denied or boot may fail; exact native-init behavior remains unknown. A compatible minimal policy was not built because the target security contexts and policy dependencies were not established.

## Thermal and power safety

The exact embedded stock config confirms `CONFIG_THERMAL=y`, `CONFIG_CPU_THERMAL=y`, `CONFIG_DEVFREQ_THERMAL=y`, `CONFIG_MTK_THERMAL=y`, `CONFIG_WATCHDOG=y`, and `CONFIG_POWER_SUPPLY=y`. Stock `modules.load` includes charger/battery, cpufreq and `oplus_ipa_thermal` modules. This does not prove thermal sensors, critical shutdown, cooling devices or charger policy will work without Android userspace and board-specific DT. No device temperature was queried this phase. v0.3 reports thermal status UNKNOWN until telemetry is read; it does not change charging, regulator or thermal settings. Do not conduct a physical boot until target thermal zones and abort limits are established.

## Bootloader and recovery decision

Existing exact-device research makes ordinary unlock plausible, but CPH2411 `.640` eligibility is not OEM-confirmed, the saved OEM-unlock properties did not prove availability, and temporary `fastboot boot` support is unknown. No OnePlus custom signing path was found. Unlock is expected to factory-reset the device. The retained OTA is not a validated hard-brick/service restore set; A/B slot `_a` is not a guaranteed fallback. **Current path disposition is Path C: blocked.** Full decision matrix is in [bootloader/recovery assessment](AURA_PHASE15_BOOTLOADER_RECOVERY_DECISION.md).

## Acceptance results

| Category | Status | Evidence | Remaining blocker |
|---|---|---|---|
| Phase 14 artifact integrity | PASS | v0.2 candidate rehash matches saved SHA-256 | None for this artifact check |
| Kernel symbol reconstruction | PASS | 170,351 kallsyms; 14,402 export markers | Reconstructed ELF base remains heuristic |
| Exported CRC recovery | PASS | 14,402 CRC records; 6,071 regular + 8,331 GPL | No original `.640` vmlinux/source build manifest |
| USB module ABI validation | PASS | 495/495 imported CRCs match exact kernel/provider | Probe and hardware compatibility untested |
| USB dependency closure | PARTIAL | Exact platform modules/order/hash/metadata closure captured | External DT providers/role/probe needs remain unknown |
| Diagnostic transport implementation | PARTIAL | v0.3 helper, hash/ABI preflight, mock/QEMU logic pass | No actual UDC, gadget bind or USB session tested |
| DTBO selection strategy | PARTIAL | All candidate overlays compose; stock-retain inference | LK selection/fixups/panel unknown |
| Native PID 1 compatibility | PARTIAL | v0.3 stages, QEMU, shell restart/reaping pass | Stock kernel + OnePlus ramdisk/LK not tested |
| SELinux compatibility | BLOCKED | Kernel SELinux enabled; PID 1 reports UNKNOWN | Native policy load/context behavior unverified |
| Thermal and power safety | PARTIAL | Kernel thermal/watchdog/power config and module list | Physical sensor telemetry and policy unverified |
| Bootloader unlock feasibility | PARTIAL | Exact-device community evidence; AOSP behavior | CPH2411 `.640` OEM gate unconfirmed |
| Temporary boot feasibility | BLOCKED | No exact CPH2411 proof | `fastboot boot` and image acceptance unknown |
| Recovery readiness | PARTIAL | Hash-verified `.640` OTA retained | No hard-brick restore or service package confirmed |
| AURA v0.3 implementation | PASS (offline) | deterministic gzip/LZ4 and boot v4 candidate built | unsigned; offline-only |
| Regression testing | PASS | 6 original mocks, USB helper guards, reproducibility, 3 normal QEMU + 4 fault QEMU cases | Generic QEMU does not model MT6895 |
| Physical boot readiness | BLOCKED | No physical activity; evidence gaps remain | Boot acceptance, SELinux, thermal and recovery gates |

## Direct answers

1. **What was built?** A v0.3 native ARM64 initramfs with truthful PID 1 readiness/degraded stages and the guarded USB plan/probe/preflight helper; its legacy-LZ4 form; and two byte-identical offline Android boot v4 images with the exact stock `.640` kernel.
2. **What blockers were eliminated?** Exact `.640` kernel symbol/CRC evidence and all seven USB/Type-C module import CRC comparisons; missing USB helper logic for planning, bounded explicit preflight/activation and fail-closed mock cases.
3. **Can stock bootloader still handle overlay selection?** Likely, if it accepts a changed boot image and stock LK/vendor_boot/DTBO are retained. The exact selected overlay remains unknown; this is inference, not confirmation.
4. **Are required USB modules ABI-compatible?** All 495 imports match exact `.640` kernel/provider CRCs. Physical driver compatibility/probe is untested.
5. **Safest supported first physical route?** No route is verified today. Path A (official unlock plus temporary boot) is only a future preference if exact CPH2411 support and recovery are confirmed. Do not boot or flash now.
6. **What genuinely blocks boot?** Missing OEM/GKI/AVB acceptance on the unsigned image, unknown exact unlock/temporary-boot behavior, unknown native SELinux behavior, unknown DTBO/LK fixups, no physical thermal telemetry, and no tested recovery after boot failure.
7. **Shortest next implementation step?** Preserve the proven v0.3 baseline and close bootloader/recovery evidence for CPH2411 `.640`, then test a native policy/SELinux startup path and define observable thermal abort conditions before any physical attempt.
8. **What requires approval?** Any phone connection or bootloader/recovery entry; OEM-unlock setting changes; unlock/data wipe; temporary boot; partition/slot/AVB writes; reset/restore; module insertion, ConfigFS/USB gadget activation, node creation or thermal/power writes on the phone. Phase 16 runbook lists separate gates.

## Deliverables and execution evidence

- [Kernel ABI report](AURA_PHASE15_KERNEL_ABI_VALIDATION.md)
- [USB bring-up report](AURA_PHASE15_USB_BRINGUP.md)
- [DTBO selection assessment](AURA_PHASE15_DTBO_SELECTION.md)
- [Bootloader/recovery decision](AURA_PHASE15_BOOTLOADER_RECOVERY_DECISION.md)
- [Phase 16 physical boot runbook](AURA_PHASE16_PHYSICAL_BOOT_RUNBOOK.md)
- [Phase 15 delivery artifacts](phase15-delivery/)
- [Raw offline acceptance log](../logs/AURA_Phase15_v03_OfflineAcceptance_20261209.txt)
- [Raw LZ4 QEMU serial log](../logs/AURA_Phase15_QEMU_v03_LZ4_20261209.txt)
- [Raw boot candidate construction log](../logs/AURA_Phase15_BootCandidate_20261209.txt)
- [Raw CRC reconstruction and validation log](../logs/AURA_Phase15_KernelABI_20261209.txt)

The Phase 12, Phase 13, Phase 14 artifacts, OTA images and incomplete vendor checkout remain preserved. No system-wide package installation was needed for Phase 15; analysis tools were installed only inside an isolated Python virtual environment. No broker or external system was contacted.
