# AURA — 30-Day Engineering Roadmap

**Prepared:** 10 December 2026  
**Status:** execution proposal; dates are relative to the next working session  
**Target:** a measurable native-Linux prototype on OnePlus 10R CPH2411, not a promise of a complete mobile OS in 30 days.

## Current verified starting point

- Latest live snapshot (10 Dec, 05:36 IST): CPH2411 / project 21862 / MT6895; OOS14.0.0.640(EX01), Android 14, kernel 5.10.198-android12-9-o-gde711a41f199, slot _b, bootloader unlocked, AVB orange, dm-verity and SELinux enforcing. This is a historical snapshot: the later read-only ADB attempt found no device, so current state must be rechecked after reconnect.
- No AURA Linux image has booted on the phone. Standard fastboot RAM boot previously returned remote: unknown command; that does not establish that every vendor-supported route is unavailable.
- Host-side v0.4 supervisor and Android image inventory prototypes have 98/98 focused tests passing. This is host evidence only, not a device safety or boot test.
- Exact vendor/ODM/product images are EROFS and retained unchanged. The available inventory helper intentionally refuses to parse EROFS. WSL Debian access currently returns Wsl/E_ACCESSDENIED.
- Current physical readiness is **NO-GO**. No custom image has been booted and no recovery route has been demonstrated end to end.

Evidence details and hashes are in [Phase 28A.1.1 refresh](AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md), [readiness report](AURA_PHYSICAL_BOOT_READINESS.md), [risk register](AURA_RECOVERY_AND_RISK.md) and [resume state](00_Master_Control/RESUME_STATE.md).

## Sprint plan

| Window | Work and tangible output | Exit evidence / dependency | Gate |
|---|---|---|---|
| Days 1–2 | Preserve baseline; reconnect read-only ADB; capture sanitized current properties, partitions and recovery-relevant state; verify retained firmware manifests and hashes | New timestamped evidence; no private identifiers; source/firmware unchanged | Read-only only |
| Days 2–4 | Restore WSL access through normal supported Windows controls; inventory preserved kernel trees without repair; record commits, dirty state, configs and toolchain | Reproducible host/source inventory; vendor checkout unchanged | No checkout repair/reset |
| Days 3–6 | Add a bounds-checked EROFS inventory path in an isolated host tool or use a trusted package already available; inspect exact vendor, odm and product ramdisks/init policy; map modules and DT providers | Parser fixtures plus read-only EROFS manifest and source paths; hash inputs before/after | Offline only |
| Days 5–8 | Close .640 inputs: boot/vendor_boot/init_boot composition, kernel config/build provenance, base DTB/DTBO selection, module ABI/CRC and partition constraints | Evidence-backed compatibility matrix with unknowns explicit | Offline only |
| Days 7–10 | Make protected v0.4 PID 1 runnable in an ARM64 environment; use bounded diagnostics, fail-closed startup and injected dependency failures | QEMU/ARM64 acceptance suite, reproducible hashes, no host-only claims | Host-only |
| Days 9–12 | Select smallest diagnostic initramfs composition and audit init/SELinux/vendor dependency behavior | File-level inclusion list, boot arguments, service graph, static review | No image boot |
| Days 11–14 | Establish recovery readiness from exact firmware and supported OEM procedures; distinguish service-only restore from user-reproducible restore | Independent verification of restore package, transport, authorization and data-loss implications | Decision review required before physical experiment |
| Days 15–18 | If all gates pass and the owner approves that concrete experiment: perform first controlled experimental boot with predeclared stop criteria, external power/thermal observation and recovery operator present | Observable PID 1 and bounded diagnostic channel, or a clean abort with stock restored | Physical approval gate; not authorized by this roadmap alone |
| Days 18–21 | If boot succeeds: validate USB diagnostics, temperatures, SELinux state, watchdog behavior and controlled return to stock; stop on any telemetry or safety ambiguity | Timestamped evidence, stock state revalidated; no module insertion or hardware-control write without its own gate | Physical approval gate |
| Days 20–24 | Stabilize display and touch research/driver path; implement minimal shell prototype on workstation, not device | Driver/DT match and input/display test plan; do not claim handset support before testing | Depends on stable boot and recovery |
| Days 22–26 | Build app service contracts and deterministic AURA Guardian, Trade paper ledger and HackLab scope workflow | Host tests; no broker orders; no unscoped active scans | Host-only |
| Days 25–28 | Benchmark small quantized LLMs and speech components on host; measure latency, memory and thermal/power assumptions; define AI permission broker API | Repeatable benchmark with model/license/hash and resource measurements | Host first; no privileged tool access |
| Days 29–30 | Integrated review: boot evidence, blocker closure, app/API contracts, security review, sprint outcome and next decision | Versioned artifact manifest and explicit go/no-go | No automatic phase advancement |

Parallel host work may proceed during hardware blockers, but it cannot satisfy device gates. If WSL or ADB remains unavailable, use only already-accessible host paths and preserve an exact continuation point; do not compensate by altering the phone or source checkout.

## Critical path and milestone

Critical path: **host/source access → exact .640 artifact and DT/module map → protected initramfs/PID 1 → recovery proof and experiment review → controlled physical boot → observable diagnostic channel → display/touch and hardware services**.

The earliest milestone already achieved is **98/98 host acceptance tests for the current mock/prototype suite**. The next unblocked technical milestone is a reproducible read-only EROFS inventory plus precise ramdisk/init dependency map. The first physical milestone remains blocked by unverified recovery and boot composition, unavailable current ADB connection, and lack of a demonstrated device boot path. A month-end handset boot is possible only if those dependencies close; it is not a commitment or a safety basis.

## Stop conditions

Stop and return to the last verified stock state if recovery integrity, battery/temperature telemetry, USB diagnostics, kernel/ramdisk compatibility or boot-chain behavior is uncertain; if the device shows unexpected boot state; or if a predeclared observation channel disappears. Never continue by trying another image, slot, partition or firmware package without a separate reviewed decision.

Related plans: [native Linux dependency roadmap](AURA_NATIVE_LINUX_ROADMAP.md), [boot architecture decision](AURA_BOOT_ARCHITECTURE_DECISION.md), [recovery master runbook](AURA_RECOVERY_MASTER_RUNBOOK.md), [physical readiness](AURA_PHYSICAL_BOOT_READINESS.md).



## Phase 28A.1.3 roadmap adjustment - 10 December 2026

The exact OOS14 `.640` EROFS inventory and saved configuration snapshot already exist. The next offline kernel milestone is now a matched CPH2411 project-21862 device-tree/initramfs build, using the MT6895-Mainline qqcandy branch only to identify reusable SoC-level components. The peer profile is project 21143/22801 and cannot supply CPH2411 GPIO, reserved-memory, charging, display/touch, or partition values. Its `/xinit` initramfs design also makes the current stock-kernel external ramdisk assumption an open question.

Before any device boot, keep the critical gates in order: (1) exact project-21862 DTB/DTBO reconciliation, (2) demonstrated kernel/initramfs contract, (3) credible thermal measurements and fail-closed policy, (4) independent watchdog/abort, (5) native init/SELinux behavior, (6) restoration rehearsal. The one-command Debian runner is `scripts/AURA_Phase28A1_ResumeEngineering.sh --full`; current direct WSL invocation remains blocked with `Wsl/E_ACCESSDENIED`.
## Phase 4 progress and revised critical path — 10 December 2026

The first v0.4 offline native build is now delivered and accepted by its host/generic tests; earlier roadmap text that treated the ARM64 PID1/QEMU stage as future is superseded. The earliest achievable milestone already passed is an exact stock-kernel Android boot-v4 candidate with a synthetic/disabled production thermal guard and generic QEMU PID1 acceptance. This is a host artifact milestone, not a handset boot.

Current critical path: (1) decode exact .640 vendor thermal policy and map raw CPH2411 provider zones/freshness; (2) prove thermal critical action, watchdog handoff and independent abort; (3) establish boot/vendor-ramdisk and SELinux init compatibility; (4) implement a bounded native USB diagnostic channel that fits the validated power policy; (5) establish a credible exact-device restore/service path; (6) re-score G01–G20. Only then consider a separate physical-action decision. No schedule date overrides these gates.

HackLab and Trade remain separate apps with independent identities/settings/data and scoped interfaces to AURA AI, as already defined in their architecture reports. Product apps, AI inference and broker integration do not belong in the first boot experiment.
