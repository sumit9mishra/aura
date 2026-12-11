# AURA Decision Register

| ID | Decision | Reason/evidence | Revisit when |
|---|---|---|---|
| D-001 | Keep CPH2411/MT6895 as primary target and OOS14 `.640` as the retained stock baseline. | Explicit project direction; exact firmware artifacts and boot candidate exist. | Only if owner changes target/baseline. |
| D-002 | Use stock `.640` kernel + a minimal protected AURA initramfs as first-boot architecture; keep the native Linux kernel port as a later mainline strategy. | Stock kernel has strongest exact-device evidence; exact `.640` open source/build inputs incomplete; mainline SoC work is recent and not CPH2411-complete. | After exact source, vendor policy, and mainline coverage are compared. |
| D-003 | No persistent experimental boot write in this mission; physical boot remains NO-GO. | Thermal, watchdog, init/SELinux, abort and restore gates are unresolved. | Only after every documented technical gate passes in a separate execution phase. |
| D-004 | v0.3 remains immutable; new logic lives in the isolated v0.4 prototype. | v0.3 reports thermal unknown but starts a root shell and retries without a bound. | Never rewrite historical v0.3; successor artifacts are separate. |
| D-005 | Thermal thresholds must come from exact device policy/evidence; never treat 116.5 °C SoC critical as normal operating limit. | Static DTB/config only prove an emergency trip exists; no normal threshold or runtime behavior has been validated. | When vendor thermal policy and sensor behavior are traced and reviewed. |
| D-006 | Do not open/arm watchdog or write thermal, USB-role or power sysfs during bring-up until full control semantics/ownership are validated. | Exact `.640` `mtk_wdt.ko` ABI (29/29 CRCs), module dependency/load order, loaded state and platform binding are confirmed; active state, timeout, LK handoff, reset behavior and open/close consequences remain unknown. Opening `/dev/watchdog` may arm it. | Audit exact source and LK handoff, then run controlled offline fault tests; keep device node unopened. |
| D-007 | AI is not in the thermal/recovery safety path; no unrestricted root/broker/destructive tools. | Safety must remain deterministic and independent of inference; existing agentic architecture. | No change planned. |
| D-008 | New guard is a read-only reference core with injected actions, not a production safety controller. | No real device thresholds or action backend are validated; tests are synthetic. | After native PID1 port, physical telemetry and failure actions are validated. |
| D-009 | Do not bypass WSL/Windows access controls to obtain a compiler. | WSL previously returned `Wsl/E_ACCESSDENIED`; host execution surface lacks discovered cross-compiler/QEMU tools. | When supported Debian access or approved build installation is available. |
| D-010 | Do not reuse Android Thermal HAL values/threshold arrays as native Linux thermal limits. | Live HAL reports severity thresholds; AOSP specifies their severity mapping and allows values to represent severity/guardbanding instead of raw sensor temperatures. | Only after exact raw driver values, vendor policy and controlled safe behavior are established. |
| D-011 | Keep the bounded v0.4 supervisor prototype host-only with platform actions disabled. | 18 new state-machine tests pass, but no target PID1, production launcher, actual shutdown backend, watchdog lifecycle or thermal contract is validated. | Port to target only after board policy, exact toolchain and recovery gates are verified. |

## Current engineering decisions — 10 December 2026

| D-012 | Keep v0.4 production thermal policy disabled until exact `.640` sensor mappings, semantics, units, freshness and board limits are validated. | Exact vendor config is encoded; ODM integers have no units/domain; only `.500` LVTS source exists. | Exact `.640` driver/config semantics and safe policy review are complete. |
| D-013 | Do not interpret the `fastchg/21862` config as CPH2411-specific policy. | File content declares `PROJECT:=21642` and hash matches the 21861 variant. | A matching exact-device source and consumer semantics establish applicability. |
| D-014 | Do not load/open the hardware watchdog from AURA during current offline phase. | `.500` source probe can reprogram and ping an already-running device; `.640` handoff and timeout are unknown. | Exact `.640` implementation plus safe heartbeat/abort/restore design is established. |
| D-015 | Do not import Android vendor init into native AURA init. | Exact `.640` rc contains Android services/properties and a userdata `tune2fs` action. | No planned revisit. |
| D-016 | Treat the v0.4 candidate as offline-only and unapproved. | It is unsigned, AVB acceptance is unknown, production policy is disabled and it safe-halts; no physical tests. | Only a separate approved physical phase after all technical safety gates pass. |
| D-017 | Use the supported explicit Debian WSL execution path; never bypass host controls. | Actual `wsl.exe -d Debian -- ...` builds/tests succeeded under approved elevation. | No change planned. |

## Current decisions — Phase 28A.1.2 — 10 December 2026

| ID | Decision | Evidence | Revisit when |
|---|---|---|---|
| D-018 | Treat exact `.640` thermal sysfs reads as synchronous provider-callback invocation, not proof of fresh sensor sampling. | Raw-image-validated disassembly: `temp_show` calls `thermal_zone_get_temp`, which calls the zone `get_temp` operation; providers can still return internal cache/fallback data. | After exact active zone/provider mapping and callback freshness are derived. |
| D-019 | Do not use `board_temp` as the sole safety sensor or accept its 25 C path as a real sample. | Exact `.640` `board_temp.ko` disassembly includes a branch returning 25,000 mC when a prior-value field is zero; the field meaning and selected zone mapping are unresolved. | When the field, branch conditions, ADC mapping and runtime sample path are confirmed from exact evidence. |
| D-020 | Keep AURA Core, Trade and HackLab on explicit registered capabilities; do not expose root, shell, device writes, live orders or unscoped scans. | Prototype integration tests confirm app-scoped grants and controlled Trade/HackLab APIs; these remain host models, not a production service boundary. | Only after OS-level IPC identity and sandbox review. |
| D-021 | Do not enable physical boot based on the latest thermal HAL snapshot or host Guardian model. | HAL returns Android service telemetry and severity thresholds; Guardian has no validated device limits, hardware shutdown, watchdog, or recovery path. | After independent device-specific thermal, abort, watchdog and restore gates pass. |



## Current decisions - Phase 28A.1.3 - 10 December 2026

| ID | Decision | Evidence | Revisit when |
|---|---|---|---|
| D-022 | Do not bypass WSL host access controls; use the existing Debian terminal continuation runner. | Direct `wsl.exe -d Debian -- ...` returns `Wsl/E_ACCESSDENIED`, including supported elevation; no setting changed. | Supported host execution becomes available. |
| D-023 | Treat the MT6895-Mainline qqcandy tree as a shared-SoC reference, not CPH2411 board support. | Target reports project 21862 / `ossi`; peer DTS cites projects 21143/22801 and carries its own board data. | A project-21862 tree is derived and reviewed against exact `.640` DTB/DTBO evidence. |
| D-024 | Do not assume the stock `.640` Android kernel will execute the substituted external header-v4 ramdisk. | Peer rootfs docs explicitly call external header-v4 ramdisk delivery unverified and instead embed an initramfs with `rdinit=/xinit`; no CPH2411 runtime evidence exists. | Exact CPH2411 kernel/bootloader ramdisk behavior is established offline and through a separately gated safe test. |
| D-025 | Keep physical AURA boot NO-GO. | Raw thermal/cooling attributes are unavailable to the shell; project-specific tree, safe sensor contract, watchdog/abort, SELinux/init and stock restore remain unverified. | All exact-device thermal, recovery, and boot-composition gates pass review. |

## Phase 28A.1.4 evidence update to D-025 - 10 December 2026

The Debian run now passes offline EROFS, native C, initramfs reproducibility, generic QEMU, and boot-v4 packaging acceptance. It creates no new evidence for CPH2411 hardware safety, watchdog/abort, external ramdisk execution, SELinux transition, or tested restoration. D-025 therefore remains active: physical AURA boot is **NO-GO**. The unsigned candidate remains offline-only and unapproved.


## Phase 28A.1.4 publication update to D-025 - 10 December 2026

The host-side CPIO and executable publication passed all 12 checksum checks. This only closes artifact delivery; it does not change D-025. Physical AURA boot remains **NO-GO** until exact-device safety, boot composition and recovery gates pass.


## Phase 4 / 28A.3 decisions — 10 December 2026

| ID | Decision | Evidence | Revisit when |
|---|---|---|---|
| D-026 | Keep physical AURA boot NO-GO despite passing offline builds/tests. | Raw CPH2411 thermal map/limits, independent abort, watchdog handoff, SELinux/init, native USB and failed-boot recovery remain unverified. | G06–G17 are supported by exact-device evidence and independent review. |
| D-027 | Treat current baseline as unlocked/orange on OOS14 `.640`; supersede older locked/green entries for present state. | Phase 4 read-only ADB reports flash locked 0, vbmeta unlocked, verified boot orange, slot `_b`. | A future verified state change is recorded. |
| D-028 | Do not import Android vendor RC files into AURA. | Live `init.mt6895.rc` imports Android services, calls `mount_all` and runs `tune2fs` against userdata; USB RC depends on Android properties/ConfigFS. | No revisit; extract only individually reviewed requirements. |
| D-029 | Keep the v0.4 candidate unapproved and offline-only. | SHA/header/component integrity pass, but signature_size is zero and LK/AVB/ramdisk/SELinux acceptance is untested. | Exact boot-chain and recovery evidence closes and a separate physical-action review passes. |
| D-030 | Do not enable production thermal policy or open watchdog. | Exact `.640` config parser/units and provider freshness unresolved; watchdog state/timeout absent and backend disabled. | Exact safe policy and handoff contract are validated offline with failure tests. |
