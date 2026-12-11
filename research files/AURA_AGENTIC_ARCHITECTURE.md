# Project AURA — Autonomous Unified Reasoning Architecture

**Approved vision: 10 December 2026 | Status: requirements approved; implementation pending**

## Mission
Build our own J.A.R.V.I.S.-inspired, local-first personal intelligent computing platform on native Linux on the OnePlus 10R CPH2411. AURA must understand objectives, plan, execute, verify and report results, rather than merely provide advice. Movie-level intelligence is aspirational, not an acceptance claim.

## Mandatory capabilities

| Capability | Required behavior | Acceptance evidence |
|---|---|---|
| Developer | Create applications from natural language, generate code, resolve dependencies, build, test, install on the phone, register launcher and maintain updates | A requested app runs natively on the handset; tests, install manifest and rollback demonstrated |
| Trade | Daily Indian stock forecasts using the owner-provided Git repository; scheduled data ingestion, signals, confidence, portfolio monitoring and error tracking | Repository pinned, licensed data, timestamped forecasts, walk-forward tests without leakage, baseline comparison and paper-trading audit |
| HackLab | Small authorized security tasks, network diagnostics, packet analysis, scoped vulnerability assessment and firmware analysis | Isolated lab test, explicit target scope, tool permissions and audit records |
| System | Monitor resources, diagnose failures and perform permitted self-healing | Injected service failure, bounded recovery and verified health |
| Personal and Research | Reminders, notes, research, scheduled tasks and persistent user-controlled memory | Restart-persistent jobs, cancellation, source provenance and privacy controls |
| Voice and multitasking | Natural-language interaction, concurrent independent tasks, progress, interruption and prioritization | Demonstrated voice workflow and multiple bounded jobs without starvation or overheating |
| Self-extension | Generate and register new tools or agents after testing | Versioned tool manifest, sandbox tests, permission review and reversible deployment |

## Proposed implementation architecture

User voice/chat/events → master orchestrator → durable task queue → specialized agents → policy/tool gateway → native Linux services. Shared inference via one lightweight quantized local model (initial candidate 1–3B, benchmark before selection); optional cloud escalation only with user consent and data minimization. Python, SQLite, llama.cpp, systemd, cgroups and MCP/Python adapters are candidate technologies, not installed or finalized components. Prefer a small custom orchestration runtime initially; evaluate heavier frameworks only if justified. Separate HackLab and Trade apps, processes, permissions and storage; narrow shared APIs. Agents share inference, not unrestricted privileges.

Each job follows observe → plan → authorize → execute → verify → report. Persist job state, budgets, deadlines, retries, cancellation, artifacts and audit events. Use bounded concurrency, priority scheduling, idle suspension and backpressure. Generated code builds in an isolated workspace with no secrets, restricted network and pinned dependencies; installation uses a narrow privileged broker, explicit manifests and rollback. Treat external content as untrusted data, not instructions. Never permit agents to rewrite their own permission policy or critical safety controls. Thermal, charger and emergency shutdown protections remain deterministic and independent of AI. No unauthorized security targets or automatic live trading; forecasts are uncertain and must be measured. No guaranteed returns.

## Delivery sequence and blockers

- Phase 28 remains the immediate priority: protected v0.4 startup, credible boot_b restoration, supervised physical Linux test only after technical gates. Stock Android is unlocked and bootable; standard temporary boot failed; native AURA boot, thermal/abort and hard-brick recovery remain unverified.
- Next: physical diagnostics, Debian integration, display/touch, connectivity and stable resource management. The 30-day native alpha target remains unchanged; full agentic functionality is not promised within that sprint.
- Independent WSL prototype work may proceed without delaying boot: task queue, mock tools, deterministic policy broker, app build/test pipeline and stock prediction adapter. WSL success is not phone success.
- After stable native Linux: benchmark shared local inference; implement permission gateway before enabling real tool actions; add memory/scheduler, Developer, System, Personal/Research, Trade and HackLab, then voice and integrated GUI. Exact later phase numbering is provisional.
- Stock repository dependency: owner previously supplied a Git path; exact path and revision have not been verified in this update. Recover it from project records before integration; do not substitute a guessed repository. Verify market data rights, prediction horizon and evaluation protocol.
- Luna-first Codex development; escalate only for concrete difficult blockers. Keep tasks small and reuse verified artifacts. No model-specific usage savings are guaranteed.

## Phase 28A.1.2 implementation status - 10 December 2026

The host-side AURA Core API prototype now implements a short-lived app-scoped capability broker, registered tool list, SQLite audit, per-app data stores, bounded concurrent task dispatch, and a one-shot scheduler. Trade paper backtests and HackLab scoped TCP diagnostics connect through this broker. Root, shell, device writes, live broker orders, and unscoped scans are denied. The local inference adapter has no model binary; no inference is running.

The prototype suite passes 19/19. These are in-process host APIs, not a production OS permission boundary. OS-authenticated IPC, encrypted memory, persistent task recovery, local model benchmarking, speech, native UI, and physical-device integration remain pending. No active network probe or financial transaction occurred.
