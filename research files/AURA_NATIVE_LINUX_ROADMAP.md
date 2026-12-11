# AURA Native Linux Roadmap — CPH2411

**Target:** Native Linux on OnePlus 10R CPH2411 / MT6895. Android-hosted/container-only Linux is not the final OS.  
**Current disposition:** Device remains stock OOS14 `.640`; physical AURA boot **NO-GO**.

This roadmap is dependency-based. A passing QEMU run cannot replace board-specific safety or recovery evidence.

## Critical dependency chain

```text
exact artifacts/source + toolchain
            ↓
protected ARM64 PID 1 + reproducible initramfs
            ↓
QEMU fault tests + exact kernel/image review
            ↓
thermal / watchdog / SELinux / USB / recovery gates
            ↓
separately gated first physical native boot
            ↓
console + telemetry + storage + native USB
            ↓
display/touch + networking + power management
            ↓
mobile UI + AURA services and independent apps
```

## Milestones and exit criteria

| Stage | Work | Exit evidence | Current dependency/status |
|---|---|---|---|
| 0. Preserve baseline | Keep `.640` firmware, current boot state, source checkout and historical artifacts immutable | Manifest/hash verification and redacted baseline log | PASS for saved artifacts; latest ADB snapshot is 05:36 IST, later connection absent |
| 1. Resolve source/build access | Pin exact source, compiler, build scripts, DT target and module ABI | Reproducible off-device reference build or a documented source gap | BLOCKED: incomplete vendor tree preserved; WSL returns `E_ACCESSDENIED`; target toolchain absent |
| 2. Derive board contract | Parse exact DTB/DTBO, memory, thermal, watchdog, USB and panel configuration | Versioned machine-readable contract with hashes and confidence | PARTIAL: DTB/DTBO index 0, thermal provider ABI resolved; raw policy/EROFS contents and final LK FDT unknown |
| 3. Protected PID 1 | Port guard into small ARM64 PID 1; no unrestricted shell; bounded startup/retries and child reaping | Cross-compiled binary, source review, fault-injection tests | BLOCKED: host Python guard/supervisor only; no compiler/QEMU |
| 4. Experimental initramfs | Reproducible minimal initramfs around exact stock kernel and selected config | Two builds with matching hashes; image structure and module order validated | NOT BUILT; thermal/action policy and target runtime missing |
| 5. Offline acceptance | QEMU boot and faults: missing/stale/hot sensors, service crash, timeout, filesystem/tool failure, no action backend | Raw logs, deterministic result, clean shutdown and no-shell fail-closed behavior | BLOCKED: current 98/98 host tests are not ARM64/QEMU |
| 6. Safety/recovery gate | Verify thermal sample freshness/limits and stock critical poweroff; watchdog; SELinux/vendor init; independent abort and stock restore | Each risk has tested evidence and an operator runbook | BLOCKED: several hardware semantics and restore rehearsal unknown |
| 7. First physical boot | Use only the exact reviewed candidate after a separate execution phase | PID 1 marker, thermal readings, stable kernel, controlled return to stock | NOT AUTHORIZED in this research checkpoint; GO/NO-GO remains NO-GO |
| 8. Basic board bring-up | Native console, power/thermal, storage, USB diagnostics, input/display | Repeatable cold boot, health logs, safe abort | Deferred until Stage 7 |
| 9. Mobile system | Debian/systemd, udev, user/session model, updates/rollback, network, power manager | Stable interactive OS with resource/security tests | Deferred until Stage 8 |
| 10. UI and apps | Launcher, separate HackLab and Trade apps, shared least-privilege AURA APIs | Independent packages, stores, icons, permissions, settings and tests | Architecture documents exist; target display/input unresolved |
| 11. AURA AI | Shared quantized inference, text then voice, audited capability broker | On-device latency/RAM/thermal benchmarks and permission tests | Candidate architecture only; no device benchmark |
| 12. Validation and release | Security, endurance, thermal, recovery, update rollback and app acceptance | Full device test matrix, no untested critical recovery path | Deferred |

## Primary and fallback approaches

1. **Primary first experiment:** stock `.640` kernel and vendor hardware stack with the smallest protected AURA initramfs. It has the strongest exact-device basis and avoids an early kernel port. It still inherits vendor initialization, SELinux and safety dependencies.
2. **Diagnostic bridge only:** Android init/vendor services followed by a controlled userspace transition can help inspect hardware, but cannot become the final Android/container-based OS.
3. **Long-term independent kernel:** build a CPH2411 board port from exact source and verified DT/firmware. The public MT6895 branch and upstream early support are not proof of `.640` parity or complete phone support.
4. **Alternative boot path:** none is currently supported by device-specific evidence. Standard Fastboot RAM boot returned `remote: unknown command`; do not assume another command works.

## Earliest achievable milestone

The earliest high-value software milestone is a reproducible ARM64 protected PID 1/initramfs that boots in QEMU under an exact build toolchain and passes injected failures. It is currently blocked by unavailable AArch64/QEMU tools and WSL `E_ACCESSDENIED`. The earliest device-information milestone is a read-only vendor/ODM thermal/init inventory after ADB reconnect or supported EROFS access.

The first *physical* milestone is later: observable protected PID 1 startup over an independent console/diagnostic path with validated thermal and recovery behavior. That milestone is not ready. The 98/98 host suite does not reduce this NO-GO gate by itself.

## Parallel work that does not block boot

- Complete AURA AI capability and job model, without real tool execution.
- Build deterministic host prototypes for Developer Agent build/test/rollback.
- Build AURA Trade paper ledger, data-freshness checks and no-lookahead backtests; use no live broker orders.
- Build AURA HackLab scope records and report workflows; active scans stay limited to owned/authorized targets.
- Build AURA Guardian status/event model independent of any LLM.

Detailed evidence: [boot architecture](AURA_BOOT_ARCHITECTURE_DECISION.md), [hardware matrix](AURA_HARDWARE_COMPATIBILITY_MATRIX.md), [thermal/power architecture](AURA_THERMAL_AND_POWER_ARCHITECTURE.md), [recovery runbook](AURA_RECOVERY_MASTER_RUNBOOK.md), [v0.4 report](AURA_V04_IMPLEMENTATION_REPORT.md), and [unresolved blockers](AURA_UNRESOLVED_BLOCKERS.md).
