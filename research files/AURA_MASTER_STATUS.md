# Project AURA — Master achievement, pending work and blocker register

**Snapshot:** 10 December 2026 — Phase 28A.1 mission continued through host-tested v0.4 guard core | **Last execution:** v0.4 guard reference tests, 10 December | **Resume:** target PID 1/initramfs port and exact thermal/watchdog policy

## 1. Executive status

Target: Autonomous Unified Reasoning Architecture (AURA), our J.A.R.V.I.S.-inspired personal agentic computing platform on native Linux on the OnePlus 10R. See the approved [agentic architecture](AURA_AGENTIC_ARCHITECTURE.md). The OnePlus remains the primary target for the accelerated 30-day sprint (early January 2027 target, not a guaranteed delivery date). Daily-driver telephony and camera are deferred.

**Major breakthrough:** bootloader unlocked successfully and stock Android still boots. Reproducible ARM64 Linux userspace and Debian rootfs exist; both have passed generic ARM64 QEMU tests. AURA has **never booted on the physical phone**. Standard temporary Fastboot boot is unavailable on the observed bootloader. The next critical milestone is a protected, observable native boot with a credible stock restoration path.

Phase 28A found no defensible persistent boot candidate yet. Phase 28A.1 resolved the bootloader-reported active `.640` DTBO index to entry 0 and statically mapped its MT6895 thermal zones, LVTS sensor indices, and 116.5 °C SoC critical trip. The stock config and live module list expose a conditional kernel thermal fallback, but no AURA thermal/watchdog/poweroff path has been tested. v0.3 still enters a local root shell while reporting thermal UNKNOWN; SELinux/vendor-init behavior, watchdog handoff, native USB and hard-brick restoration remain unresolved. **Physical boot remains NO-GO.** See [Phase 28A report](AURA_PHASE28A_PROTECTED_BOOT_PREPARATION.md) and [Phase 28A.1 engineering results](AURA_PHASE28A1_ENGINEERING_RESULTS.md).

Status terminology: PASS = verified within stated test scope; PARTIAL = some implementation/evidence exists; BLOCKED = prerequisite missing; PENDING = not implemented or not tested. Emulator PASS is not handset PASS.

## 2. Current device and host baseline

| Item | Last verified state |
|---|---|
| Device | OnePlus 10R CPH2411 / OP5566L1, MT6895, project 21862 |
| Firmware | CPH2411_14.0.0.640(EX01), Android 14 |
| Kernel | 5.10.198-android12-9-o-gde711a41f199 |
| Slot | b |
| Bootloader | Unlocked; Orange verified-boot state observed by read-only ADB in Phase 28A.1 |
| Android | boot_completed=1; ADB authorized; SELinux Enforcing |
| Boot capacity | boot_a/b and vendor_boot_b: 64 MiB, live Phase 21 query |
| Host | Windows 10, 16 GB RAM, 12 logical CPUs; Debian 13 WSL2 |
| Development access | Debian 13 WSL was used in earlier phases; current session has Windows Python only. Prior WSL launch returned `Wsl/E_ACCESSDENIED`; compiler/QEMU/ADB/Fastboot not found on current PATH or checked project paths |
| Device changes | Unlock changed persistent lock state; userdata erase extent not audited. No explicit flash, erase, slot switch, root or custom-image boot command performed |
| Current activity | No phone action queued; leave stock Android running |

## 3. Achievements and remaining limitations by phase

| Phase | Achievement | Status / limitation |
|---|---|---|
| Initial / 1–2 | Android rollback to exact OOS14 .640; device identity, partition map, OTA extraction and boot-chain verification | PASS for baseline and retained artifacts; not full-device backup |
| 3–5 | Native Linux architecture, kernel source and build-input investigation, DTB/DTBO mapping, host feasibility | PARTIAL: exact .640 source/build recipe not established |
| 6–8 | Product configuration and Git provenance investigation; active WSL session inventoried | PARTIAL: public .500 source is not proven identical to .640; incomplete vendor checkout preserved |
| 9–11 | Recovery artifact and firmware audit; isolated workspace; stock-kernel-first implementation decision | PASS for audit scope; recovery after custom failure untested |
| 12 | Reproducible minimal ARM64 initramfs; C PID1, mounts, shell, child reaping and restart tested | PASS in generic ARM64 QEMU, not MT6895 |
| 13 | Diagnostic userspace v0.2; local console, read-only USB/thermal probes, degraded startup and mock tests | PASS offline/QEMU; no physical USB or thermal protection |
| 14 | Stock .640 kernel repacked with custom ramdisk, boot v4 and legacy LZ4 | PASS offline; unsigned candidate, not handset tested |
| 15 | v0.3 reproducible; exact seven USB/Type-C modules, 495/495 imported CRC matches; guarded module loader | PASS for ABI/packaging; no physical module probe or gadget bind |
| 16.1 | Live Android preflight; payload and six boot-chain artifacts rehashed; candidate verified | PASS for inspection; Android thermal data does not establish native protection |
| 16.2–18 | Read-only Fastboot inspection and return to Android | PASS for inspection; initial unlock eligibility false was later superseded; physical boot and USB blocked |
| 19 | Configured Debian 13 ARM64 minbase rootfs built twice identically; signed repository and user-mode tests | PASS for reproducibility and userspace checks |
| 20 | Panel/touch alternatives mapped from stock artifacts | PARTIAL: actual bound hardware/overlay unknown |
| 21 | Host access, live partition capacities and unlock eligibility verified | PASS for development access; pending OTA status unknown |
| 22 | Supported unlock with owner volume-button confirmation; stock Android verified afterward | PASS on phone; no need to unlock again |
| 23 | Exact stock boot.img RAM download succeeded, boot operation rejected with remote unknown command; Android restored by reboot | PASS for capability investigation; no kernel executed from RAM; no AURA boot |
| 24 | Stock ADB/Fastboot communication confirmed | BLOCKED for native USB; stock interfaces are not AURA diagnostics |
| 25 | Full-system ARM64 QEMU Debian boot, Bash PID1, mounts, package audit, utilities, clean shutdown | PASS in emulator; systemd PID1 and MT6895 untested |
| 26 | Post-unlock stock DRM and panel/touch module inventory | PARTIAL: detailed sysfs/proc reads denied; actual panel unknown |
| 27 | Stock WLAN/BT and shared connectivity dependencies identified | PARTIAL: no native radio functionality tested |

## 4. Pending work — why and what closes it

Priority: P0 = first physical boot critical path; P1 = usable native Linux; P2 = AURA prototype features; P3 = deferred daily-driver features.

| ID / priority | Pending deliverable | Why incomplete | Completion evidence required |
|---|---|---|---|
| B01 / P0 | Protected boot candidate v0.4 (proposed) | v0.3 lacks proven fail-closed thermal/abort behavior | Reproducible candidate, bounded startup tests, failure injection, target-compatible protection and credible abort independent of USB |
| B02 / P0 | Concrete boot_b restoration protocol | Standard RAM boot rejected; stock files retained but restoration after custom failure not demonstrated | Exact target/hash/capacity checks, reachable recovery mode, reviewed restoration procedure and verified return to stock after controlled experiment |
| B03 / P0 | Hard-brick recovery assessment | No proven service/BROM rescue or complete device backup | Model-specific authorized-service recovery evidence; explicitly document residual risk before physical experiment |
| B04 / P0 | Native thermal, battery and charging protection | Android HAL readings and kernel config do not prove native policy; sensor/cooling reads restricted | Validated sensor mapping, conservative limits, effective independent protection and abort; no arbitrary charger/register changes |
| B05 / P0 | Early init, SELinux and vendor ramdisk integration | Custom /init precedence and policy compatibility unverified on stock kernel | Compatible startup behavior with measured evidence; no assumed permissive state |
| B06 / P0 | First physical AURA boot | No working standard temporary boot; unlocked custom acceptance unknown; B01–B05 unresolved | Target kernel execution and AURA PID1 evidence on CPH2411; bounded run and successful return to stock |
| B07 / P0 | Early diagnostic visibility | No established native UART or USB channel | Observable target startup/failure markers and reliable retrieval path; independent abort remains required |
| B08 / P1 | Native USB serial/gadget | Seven-module CRC closure does not establish probe, role or enumeration | Real UDC 11201000.usb0 or 11211000.usb1, correct role, host enumeration and controlled/authenticated diagnostic channel; dummy UDC excluded |
| B09 / P1 | Native Debian rootfs | Phase 19/25 only emulated; persistent storage and device management not integrated | Debian shell/services on handset; safe rootfs storage, mounts, device nodes, process lifecycle and reboot tests |
| B10 / P1 | systemd and udev integration | systemd version tested, not systemd PID1; stock kernel differs from QEMU | Actual service manager boot or documented alternative, working device management and logs |
| B11 / P1 | Display | BOE NT37701A/Tianma ILI7838A alternatives; active panel/DTBO unknown | Identify actual binding, working DRM/framebuffer output on native Linux |
| B12 / P1 | Touch | Synaptics S3910 family known, actual binding/input path unverified | Native input events, calibrated touch and interaction test |
| B13 / P1 | Wi-Fi | MT6895 WLAN needs shared conninfra/connadp/connfem, WMT, modem/power providers and firmware | Native driver probe, scan, association, IP and traffic test using authorized network |
| B14 / P1 | Bluetooth | BT driver and btif/shared providers identified, firmware and native HCI untested | Native HCI enumeration, pairing and controlled data test |
| B15 / P1 | Power management and stability | Suspend/resume, charging, thermal throttling and battery life not validated | Supervised stability, idle/load measurements, suspend/resume and safe charging tests |
| B16 / P2 | Rebuildable device kernel | Exact .640 source/product config/toolchain and vendor packaging not pinned; .500 source only fallback | Reproducible compatible kernel with validated module ABI; not mandatory for initial stock-kernel route |
| B17 / P2 | Mobile GUI and AURA launcher | No native display/touch yet | Lightweight interface, settings, app launch and resource measurements |
| B18 / P2 | Local AI runtime | Native OS unavailable; model size, latency, memory and thermal budget not measured | Small quantized model running locally with measured RAM/CPU/latency and safe sustained operation |
| B19 / P2 | AURA HackLab | Tool inventory and permission model are planning artifacts, not deployed app | Separate app/process/storage, authorized scope, isolated tools, audit and permission tests |
| B20 / P2 | AURA Trade | Architecture and risk-engine design exist; implementation and data rights not established | Separate app/storage, licensed data, deterministic signals, backtest/paper execution, risk limits and audit; no live orders by default |
| B21 / P2 | Packaging, updates and security | No production image/update or recovery lifecycle | Reproducible releases, integrity manifests, least privilege, update/rollback and security tests |
| B22 / P3 | SIM, calls, SMS, VoLTE, mobile data, GPS, camera, audio and other daily-driver peripherals | Vendor modem/HAL/firmware and native integration not validated; deferred from initial sprint | Individual functional and stability tests; licensing and calibration preserved |

## 5. Verified artifact register

Paths are relative to the existing research-files workspace unless otherwise specified. Hashes below are recorded in source reports, not newly computed from the user's local drive for this document.

| Artifact | Recorded size | SHA-256 |
|---|---:|---|
| C:\AURA\Recovery\payload.bin | 6,481,355,148 | 547139502ccef49f77160dc23314cce2b1b37ab5353f70bb6ccd3b0458dfa6e8 |
| Exact stock boot.img | 67,108,864 | 69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea |
| phase15-delivery/initramfs-v0.3/aura-cph2411-oos14-640-boot-v0.3.img | 23,625,728 | 1b99d20ce489053e0edb30c74c29feef732889c6e903bfddf7fa577b6fb72ba4 |
| phase19-delivery/artifacts/debian13-arm64-configured.tar.xz | 44,479,548 | 27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b |
| phase25-delivery/debian-qemu-test.cpio.gz | 79,081,858 | 764f202053c2a52293cfe96b113ce77dd7c74b0b20c56d378908eeadc77b20a6 |

The Phase 25 archive is QEMU-only, not a phone boot image. Stock vendor_boot, DTBO and vbmeta chain are also retained and verified; see Phase 16 recovery report for full hashes. Preserve all accepted artifacts and failed-test logs.

## 6. Phase 28 onward — proposed execution order

1. Read current context section 42 and Phase 22/23/25 results. Do not repeat completed unlock, RAM boot, firmware extraction or accepted builds without a concrete reason.
2. Develop protected v0.4 startup and test failure/timeout behavior offline; resolve SELinux/vendor-init and thermal/abort gaps.
3. Establish concrete boot_b restoration and assess hard-brick residual risk. Verify exact live identity and recovery prerequisites before any write. Do not assume slot_a is spare.
4. Only after the physical safety and restoration gates are met, conduct a supervised minimal boot experiment. Preserve stock vendor_boot, DTBO, vbmeta and unrelated firmware. Record actual acceptance, kernel/PID1 evidence, diagnostic output and restoration result.
5. Bring up physical USB, then native Debian, display/touch and connectivity. Work on independent userspace tests while hardware gates are blocked.
6. Add lightweight GUI and local AI after stable native operation; implement HackLab and Trade independently with their own permission boundaries.

**Model workflow:** use the user's preferred Luna-first workflow in Codex; escalate only for a concrete difficult blocker. This is a preference, not a claim about model availability or entitlement. Keep prompts focused and append measured results to context and risk register.

## 7. Evidence index and caveats

Primary current sources: `context(8).md` section 42 (local master `context.md`), `AURA_ACCELERATED_EXECUTION_SUMMARY.md`, `AURA_RECOVERY_AND_RISK(7).md` final update, `AURA_PHASE21_HOST_MOBILE_READINESS.md`, `AURA_PHASE22_BOOTLOADER_UNLOCK_RESULTS.md`, and Phase 23–27 reports. Earlier technical evidence: Phase 12–16 implementation/ABI/recovery reports, Phase 19 rootfs report, security tool inventory, permission/safety model, trading architecture and risk engine. Raw execution logs are retained under `C:\AURA\logs`; research files under `C:\AURA\research files`; Linux implementation under `/home/sumit/AURA`.

Historical locked/green and unlock-ineligible entries are superseded by Phase 22. The unlock does not grant Android root or guarantee modified-image acceptance. Stock boot recovery after the RAM probe is not evidence of recovery after a persistent flash. No hard-brick guarantee exists. No native thermal protection or AURA hardware functionality is claimed. The 30-day target is a planning objective, not a measured percentage or forecast.

This consolidated register is a new snapshot, not a replacement for raw evidence or the master context. Priorities and IDs B01–B22 are editorial tracking decisions; proposed v0.4 and later work are not completed deliverables. No live phone or host commands were executed to prepare this file.

## 8. Approved agentic requirements — additional pending deliverables

| ID / priority | Deliverable | Why pending / acceptance |
|---|---|---|
| B23 / P2 | Master orchestrator and shared inference | No agent runtime; demonstrate bounded task delegation and verification |
| B24 / P2 | Developer agent | No native app pipeline; build, test, install, launch and roll back a requested app |
| B25 / P2 | Persistent memory and multitasking | No durable scheduler; demonstrate concurrent jobs, cancellation and restart recovery |
| B26 / P2 | Daily stock prediction integration | Exact owner Git path/revision unverified; licensed data, timestamped forecasts, walk-forward evaluation and paper mode required; extends B20 |
| B27 / P2 | Authorized HackLab agents | No deployed tools or scope broker; demonstrate isolated authorized lab tasks; extends B19 |
| B28 / P2 | System self-healing and guardian | No runtime policy broker; demonstrate denied unsafe actions and verified bounded service recovery |
| B29 / P2 | Voice, personal and research agents | No native audio/agent integration; demonstrate voice, scheduled tasks and sourced research |
| B30 / P2 | Self-extension | No versioned agent/tool registration pipeline; demonstrate tested reversible extension without privilege escalation |

All B23–B30 are PENDING; they extend existing B01–B22, not completed phases. Phase 28 and the 30-day native alpha objective are unchanged. See AURA_AGENTIC_ARCHITECTURE.md for requirements, proposed stack and acceptance tests.

## 9. Phase 28A.1 update — 10 December 2026

- Live ADB remains CPH2411 / OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, slot `_b`, unlocked/orange, SELinux Enforcing. No device-changing operation occurred in Phase 28A.1.
- AOSP-defined `ro.boot.dtbo_idx=0` and `ro.boot.dtb_idx=0` confirm the bootloader-reported overlay and base DTB indices for the current boot. The exact retained `.640` DTBO image hash matches its Phase 15 manifest; entry 0 supports project 21862. Remaining uncertainty is final FDT fixups, not the reported index.
- Entry 00 statically maps 42 thermal zones, including MT6895 LVTS sensor IDs 0–25 and a 116.5 °C `soc_max` critical trip. Exact stock config enables LVTS as a module and a 100 ms emergency-poweroff fallback. The live stock Android kernel has `soc_temp_lvts` loaded. AURA driver probe, monitoring, trip response and shutdown remain untested.
- Watchdog DT node is `mediatek,mt6895-wdt` at `0x1c007000`; live `/dev/watchdog0` is root-only. `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y`; watchdog active state/timeout and early PID 1 handoff are unknown. It was not opened.
- Android USB is configured and connected over RNDIS+ADB; UDC and role-switch entries are present, but the UDC state is hidden from shell and no AURA gadget enumeration was tested. Thermal sysfs type/temp values for all 51 live zones are likewise denied to shell; Android Thermal HAL current readings and cached readings disagree.
- Added isolated read-only `aura_fdt_audit.py` and fail-closed snapshot `aura_thermal_preflight.py`. **20 unit tests pass**. These do not prove native thermal safety.
- Evidence/report: [Phase 28A.1 engineering results](AURA_PHASE28A1_ENGINEERING_RESULTS.md); logs in `../logs/AURA_Phase28A1_*`. Phase 12–25 accepted images, the `.640` firmware, incomplete vendor checkout and previous research were not modified.
- WSL launch returned `Wsl/E_ACCESSDENIED`; it was not bypassed. Windows Python 3.13.5 ran the static parser and tests.

**Next gate:** integrate exact entry-00 thermal mapping, compatible vendor module dependencies, a bounded monitor and early watchdog policy in an isolated v0.4; fault-inject missing/hot sensors and watchdog failures in host tests. Then review SELinux/early-init, poweroff, native USB, and stock boot_b recovery. No physical boot or partition write is approved by the Phase 28A.1 result.

## 10. Autonomous mission continuation — 10 December 2026

- Confirmed v0.3 PID 1 defect in preserved source: thermal `UNKNOWN` does not prevent an unrestricted root shell and indefinite retry. v0.3 is unchanged.
- Added `phase28a1-delivery/v04-prototype/aura_v04_guard.py`, a read-only thermal/power policy and monitoring decision core, plus tests. **33/33 host tests pass**; see `../logs/AURA_Phase28A1_v04Guard_Tests_20261210.txt` (SHA-256 `edb0a2390b79af7c50216a84940881c4a60143969aa2b7bcbab51b542f331a23`). Tests use synthetic data and do not execute hardware actions.
- Added consolidated boot decision, thermal architecture, v0.4 implementation, test, physical readiness, blocker and research-index documents. Added `00_Master_Control` dependency plan, tracker, decision register and resume state.
- Recent MT6895 upstream SoC/Poco X4 GT and clock-controller submissions are promising source leads, not a OnePlus 10R board port. Exact links and limits are documented in the boot/thermal reports.
- No v0.4 initramfs, target PID 1, boot image, QEMU test or phone operation was performed because the available Windows session lacks an AArch64 compiler/QEMU and prior WSL launch was denied by `Wsl/E_ACCESSDENIED`. No bypass attempted.
- **Physical boot remains NO-GO.** Next: obtain supported build-host access, inspect exact `.640` vendor thermal/init/watchdog sources, derive a reviewed production thermal policy, then port/build/test protected PID 1 and QEMU fault cases. The current Python guard has no shutdown, reboot or watchdog backend.

## 11. Watchdog source refinement — 10 December 2026

Retained `.640` config records `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y` and `CONFIG_WATCHDOG_OPEN_TIMEOUT=0`. Android common 5.10 `watchdog_dev.c` can continue pre-userspace pings when a registered driver reports the watchdog already running. This is conditional generic-core evidence, not confirmation that the exact MT6895 driver/LK handoff satisfies it. No node was opened; watchdog remains a P0 blocker. See [thermal/power architecture](AURA_THERMAL_AND_POWER_ARCHITECTURE.md#watchdog-handoff-source-review-conditional) and [source](https://android.googlesource.com/kernel/common/%2B/refs/tags/android12-5.10-2024-05_r8/drivers/watchdog/watchdog_dev.c).

## 12. Exact `.640` watchdog module and live binding — 10 December 2026

- Exact retained `.640` `vendor_boot.img` CPIO inspection found `mtk_wdt.ko` (29,912 bytes; SHA-256 `61903b20a3f8d6024c3ff218c8c63b77de912739b5d17e745b711ab346ee4472`), with no `modules.dep` dependencies and `modules.load` position 15. It is preserved as an isolated copy under `phase28a1-delivery/v04-prototype/artifacts/`; original firmware was not changed.
- ELF64/AArch64 symbol audit: 29/29 imported CRCs match the exact `.640` stock-kernel export tables; `vermagic` matches `5.10.198-android12-9-o-gde711a41f199`. The module aliases legacy `mediatek,mt6589-wdt`, while DT node includes both MT6895 and legacy compatibles. The binary includes reset-controller code; MT6895 reset behavior is still unvalidated.
- Read-only live ADB confirms `mtk_wdt` is loaded and `watchdog0` is bound to platform device `1c007000.watchdog` using `mtk-wdt`. Timeout/state access is missing or denied. The node remained unopened; no ioctl, insertion or hardware action occurred.
- Public upstream `mtk_wdt.c` shows a plausible boot-running path (`WDOG_HW_RUNNING` detection followed by watchdog start) and Android common 5.10 has conditional background ping behavior. The exact `.640` source is not present locally; OnePlus's visible public MT6895 branch is Ace Race/Android 12.1, not a proven `.640` match. This comparison cannot close the timeout/handoff/reset risk.
- Combined host suite **40/40 passed**. This validates parsers, synthetic guard cases and static ABI tables, not watchdog operation or physical boot. Detailed evidence and SHA-256 values are in [Phase 28A.1 engineering results](AURA_PHASE28A1_ENGINEERING_RESULTS.md).
- **NO-GO unchanged.** P0 open items are active watchdog state/timeout/LK ownership, exact reset semantics, thermal sample freshness/normal limits, native critical poweroff, SELinux/PID1/vendor handoff, native diagnostics and recoverable boot path. The prior filtered module listing omitted `mtk_wdt`; the dedicated log supersedes that incomplete view.


## 13. Phase 28A.1.1 live refresh and supervisor prototype — 10 December 2026

- Fresh read-only ADB verifies CPH2411 / project 21862 / MT6895, `CPH2411_14.0.0.640(EX01)`, Android 14, kernel 5.10.198, slot `_b`, unlocked/orange, verity enforcing, SELinux enforcing, and DTB/DTBO 0. Battery was 100%/full at 23.4 C and USB-powered. The sanitized evidence SHA-256 is `B7D6D5783CD9B52246652F36291C28D7C18B7EE3EA74AB03F3B73ECD8D72C85E`.
- Read-only snapshot lists 51 thermal zones, 11 cooling devices, `mtk_wdt` loaded/bound, `/dev/watchdog0` root-only, pstore directory restricted, and `/proc/last_kmsg` absent. Android USB is configured for ADB; this does not prove native Linux USB.
- Android Thermal HAL status 0 and readings were captured alongside different cached CPU/GPU/NPU values and severity thresholds. AOSP says values may encode severity/guardbanding, so none become AURA operating limits. Raw Linux thermal reads, freshness, cutoff and normal policy remain unknown.
- Exact stock thermal provider module/dependency and CRC chain is resolved statically: 145 kernel and 3 cross-module CRC matches, including LVTS → Oplus project providers. This does not establish native probe or shutdown.
- Added host-only `aura_v04_supervisor.py`; 18 new supervisor tests pass. Deterministic combined host suite is **84/84**. The prototype has no production PID 1, process launcher, resource/cgroup enforcement, shutdown/reboot, watchdog, or target image.
- Windows has ADB/Python, but no ARM64 compiler, QEMU, `mkbootimg` or `dtc` on PATH/project root. WSL returns `Wsl/E_ACCESSDENIED`; no bypass attempted.
- **Physical AURA boot stays NO-GO.** The refreshed baseline and passing host tests do not close thermal, watchdog, SELinux/vendor-init, native USB, abort, or stock-restore gates. Details: [Phase 28A.1.1 report](AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md).

## 14. EROFS inventory boundary and current continuation — 10 December 2026

- The exact retained `.640` vendor, odm and my_product images match the partition manifest and contain EROFS superblocks. The local inventory tool safely refused content parsing because it is not an EROFS implementation; no firmware file was changed. This narrows the next host-side requirement to a supported EROFS reader or a read-only ADB reconnection.
- The read-only ADB filename scan failed because no device was attached; the follow-up device list remained empty. Section 13's last successful ADB snapshot remains the latest verified phone state. No new phone state is inferred.
- New generic sparse-image and format-inventory code passes regression tests. Current combined host suite: **98/98**. No QEMU, target build or native boot occurred.
- **Physical AURA boot remains NO-GO.** EROFS content, native thermal policy, target PID1, watchdog lifecycle, SELinux/vendor init, native USB, independent abort and recovery remain unvalidated. See [current detailed checkpoint](AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md).

## 15. Phase 28A.1.1 roadmap and app/system architecture synthesis � 10 December 2026

- Added the [30-day execution roadmap](AURA_30_DAY_EXECUTION_ROADMAP.md), linked to the existing dependency-based [native Linux roadmap](AURA_NATIVE_LINUX_ROADMAP.md). The sprint target is aspirational; physical boot has separate technical and decision gates.
- Added designs for the [Developer Agent](AURA_DEVELOPER_AGENT_DESIGN.md), [AURA Trade](AURA_TRADE_ARCHITECTURE.md), [AURA HackLab](AURA_HACKLAB_ARCHITECTURE.md) and [AURA Guardian](AURA_GUARDIAN_ARCHITECTURE.md). Each describes app/service boundaries and unimplemented gates explicitly. Existing Trade/HackLab detailed requirements remain the canonical feature specifications.
- Added [execution summary and continuation point](AURA_FINAL_EXECUTION_SUMMARY.md). The exact current count is still 98/98 host tests; latest log is logs/AURA_Phase28A1_MasterMission_TestSuite_98_20261210_2.txt, SHA-256 C4B4BFFF57A55B96D0B999B3FF7339453A8B229CDC351EDDB5F933F9FBED9051.
- No tests were run and no application or OS service was implemented by this documentation update. WSL remains blocked, EROFS content inventory is pending, and ADB is disconnected after the historical 05:36 IST baseline.
- **Physical boot remains NO-GO.** No device action occurred in this synthesis. Resume from 00_Master_Control/RESUME_STATE.md; research index is updated.

## Current execution checkpoint — Phase 28A.1 — 10 December 2026, 08:13 IST

- Supported explicit Debian WSL2 execution now works; the former Wsl/E_ACCESSDENIED issue is resolved without bypass. ARM64 tools, QEMU, EROFS tools, DTC, CPIO, LZ4 and mkbootimg ran successfully.
- Fresh serial-redacted ADB confirms CPH2411 / MT6895 on OOS14 `.640`, Android 14, slot `_b`, unlocked/orange, verity enforcing, SELinux Enforcing; battery 100%, 22.3 C. No device setting or hardware state was changed.
- Exact `.640` vendor/ODM/my_product EROFS trees are inventoried and hash-verified. Selected init, fstab, USB, thermal, charging, VINTF and SELinux evidence is captured under `05_SELinux_and_Vendor_Init/erofs_snapshot_20261210_v2`. Vendor init has Android userdata `tune2fs`; Android thermal and USB services rely on Android properties/services. Do not reuse these actions for AURA.
- C implementation compiled as static AArch64; native tests 18/18 host + 18/18 AArch64. Generic ARM64 QEMU PID 1 suite 5/5. Preserved Python suite 98/98. Production policy is deliberately disabled, so PID 1 safe-halts and the artifact is not a usable native Linux image.
- New offline v0.4 boot v4 candidate: 21,278,720 B; exact stock kernel; 4 KiB aligned; under 64 MiB capacity. Signature is absent (0 B vs stock 4096 B), AVB acceptance untested. Candidate stays **NOT APPROVED FOR PHYSICAL BOOT**.
- Thermal config and source findings are recorded in `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`. Exact readable ODM threshold integers lack units/domain; a charging profile path mismatch exists; available OnePlus CPH2411 source is `.500`, not `.640`. Watchdog and production thermal actions remain disabled.
- Physical boot is **NO-GO**. No boot, flash, partition write, root, module insertion, watchdog open, sysfs write, reboot or Fastboot transition occurred. Stock restore has not been rehearsed.
- Full report: `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md`; current exact continuation: `00_Master_Control/RESUME_STATE.md`.

### Thermal-source follow-up — 10 December 2026

The exact `.640` thermal and ODM configurations are now inventoried; `thermal_core` depends on Android properties/MIPC/HAL socket and uses encoded policy files. Readable ODM threshold integers have unresolved units/domain, and the project 21862 fast-charge file says `PROJECT:=21642`. Available device kernel source is CPH2411 `.500`, not `.640`; LVTS sampling and watchdog behavior from that source are not accepted as guaranteed `.640` behavior. Production policy and watchdog remain disabled. No phone state changed. See `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`.

## Current engineering checkpoint — Phase 28A.1.2 — 10 December 2026

- Direct read-only ADB reconfirmed the unlocked/orange OOS14 `.640` `_b` baseline, Android 14, SELinux Enforcing, and 100% USB-powered battery. The current ThermalHAL display remains Android telemetry only.
- Exact stock `.640` kernel disassembly and raw-image byte matching now prove each sysfs `temp_show` read reaches the thermal-zone provider callback synchronously. Provider-to-zone mapping, provider freshness, board-temp 25 C fallback meaning, and safe limits remain open. Native production thermal policy stays disabled.
- Added host-side Core/Developer/Trade/HackLab/Guardian prototypes and distinct Trade/HackLab app manifests, desktop-entry stubs, icons and app-data paths. The final suite passes 19/19; these prototypes are not native mobile GUIs or a device Guardian service.
- Phase 12 initramfs hash is unchanged; kernel checkout remains clean; original stock boot and unapproved v0.4 hashes are unchanged. No phone state, partition, source checkout or firmware was modified.
- **Physical boot remains NO-GO.** Continue with exact zone/provider/DT mapping, vendor policy decode, sensor-fault contract and watchdog/abort design. See the updated `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md` and `00_Master_Control/RESUME_STATE.md`.


## Current engineering checkpoint - Phase 28A.1.3 - 10 December 2026

- WSL direct execution now returns `Wsl/E_ACCESSDENIED`, including the supported elevated probe. Host policy/security settings were not changed; the existing Debian terminal remains the intended execution path.
- Live read-only ADB baseline identifies CPH2411 / OP5566L1 / `ossi`, project 21862, MT6895, OOS14 `.640`, slot `_b`, unlocked/orange, dm-verity enforcing, SELinux Enforcing. Evidence: `../logs/AURA_Phase28A1_LiveDeviceReadOnly_20261210T044232Z.txt` and `../logs/AURA_Phase28A1_UsbAndPstoreReadOnly_20261210T045244Z.txt`.
- A current MT6895 mainline community branch supports the qqcandy peer, not project-21862 CPH2411. Its documented built-in `/xinit` approach leaves external header-v4 ramdisk acceptance unverified. Use as source reference only; do not transplant board files.
- Windows Python 3.13.5 runs: master suite 98/98 and AURA subsystem suite 19/19 pass. New resumable Linux runner passes `bash -n` but is not executed under Debian. Previous ARM64/QEMU evidence remains from its saved Debian log; no new QEMU run occurred.
- Phase 12, exact stock boot, and retained v0.4 candidate hashes still match. Source/asset manifest now covers 28 files and hashes to `e3bb810c7a0c5ffd8ac7b7aae0299e40b57b39dfaf3028701fea221742e1b047`.
- **Physical boot remains NO-GO.** Exact CPH2411 DT, raw thermal access/policy, watchdog/abort, boot ramdisk acceptance, native SELinux/init and tested restoration are not closed. See `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md`.

- Offline candidate structure was independently rechecked on Windows: exact stock kernel bytes retained; v4 candidate is unsigned, aligned, within the recorded boot capacity, and unchanged by the check. Evidence and log hash are in `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md` and `../logs/AURA_Phase28A1_CandidateStructureReadOnly_20261210T050937Z.txt`. This does not clear physical boot; status remains **NO-GO**.


## Current engineering checkpoint - Phase 28A.1.4 - 10 December 2026

- Debian --full runner completed with OVERALL=PASS. The preserved full log and component evidence are indexed in the consolidated execution report.
- EROFS checks and exact vendor/ODM/product config inventory passed; 272-file snapshot and hashed vendor-init dependency map are current.
- Acceptance passed: 63 Python master tests, 19 subsystem tests, 18/18 host C tests, 18/18 AArch64 C tests under qemu-user, and 5/5 generic ARM64 QEMU PID 1 scenarios. Deterministic initramfs comparisons passed.
- Offline v0.4 candidate remains unsigned/unapproved. Production CPIO and ARM64 build outputs are now published under phase28a1-delivery/v04-prototype/artifacts/v0.4-native-build-20261210T052840Z; all 12 SHA256SUMS checks passed. Publisher log is ../logs/AURA_Phase28A1_PublishV04Artifacts_20261210T055052Z.txt.
- Original Phase12, stock boot, Phase25 baseline, kernel checkout and incomplete vendor checkout preserved. No phone commands were issued.
- Physical boot remains **NO-GO** until the CPH2411 project-21862 DT, thermal, watchdog/abort, external ramdisk, SELinux/init and recovery gates close.

## Phase 4 / 28A.3 physical hardware validation — 10 December 2026

- Fresh read-only ADB confirms CPH2411 / OP5566L1 / project 21862 / MT6895, OOS14 .640, Android 14, kernel 5.10.198-android12-9-o-gde711a41f199, slot _b; current bootloader state is unlocked/orange, verity enforcing, SELinux Enforcing. Do not rely on prior locked/green snapshots.
- DTB/DTBO properties report 0/0; exact entry 0 supports project 21862. Final FDT/panel fixups remain unknown.
- Read-only hardware snapshot found 51 Android thermal zones, 11 cooling devices, 100% Full battery at 24 °C, USB online, loaded mtk_wdt and root-only watchdog node. Raw thermal-zone attributes and Type-C/pstore reads are denied to the shell.
- Live vendor RC evidence confirms Android-specific imports, mount_all and a tune2fs command against userdata; never transplant vendor RC wholesale. Exact .640 thermal daemon/source analysis remains in 03_Thermal_and_Power.
- v0.4 offline candidate: independent boot-v4 structure/hash check PASS, native artifact manifest 12/12, Python 63/63. Prior C 18/18 host, 18/18 AArch64 qemu-user and generic QEMU 5/5 remain valid offline tests. Candidate is unsigned/unapproved.
- Phase 4 produced 18 required reports/runbooks under 25_Phase4_Physical_Hardware_Validation. The authoritative physical decision remains NO-GO due unresolved thermal thresholds/freshness, independent abort/watchdog, init/SELinux/USB handoff and recovery.

Start from 25_Phase4_Physical_Hardware_Validation/00_Master_Control/AURA_PHASE4_MASTER_EXECUTION_REPORT.md and 00_Master_Control/RESUME_STATE.md. Raw ADB/vendor/thermal logs are under ../logs/; no device setting, control, boot, partition or firmware operation was performed.
