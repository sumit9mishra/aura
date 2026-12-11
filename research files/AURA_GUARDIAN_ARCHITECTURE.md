# AURA Guardian — Deterministic OS Safety and Health Service

**Status:** architecture proposal; current v0.4 supervisor is a host-only model, not a device safety service.  
**Related:** [thermal and power architecture](AURA_THERMAL_AND_POWER_ARCHITECTURE.md), [physical boot readiness](AURA_PHYSICAL_BOOT_READINESS.md), [v0.4 implementation report](AURA_V04_IMPLEMENTATION_REPORT.md), [permission model](AURA_PERMISSION_AND_SAFETY_MODEL.md).

## Role and authority

Guardian is a small deterministic service that reports system health, enforces resource budgets for AURA jobs, and requests safe service-level recovery when a declared condition is met. It does not depend on the LLM for thresholds or decisions. It is separate from the AURA apps and AI, and does not expose root or raw hardware controls to them.

Guardian cannot make an unverified kernel, thermal driver, charging policy or watchdog safe. Hardware enforcement must be supplied by validated kernel/platform components. If required telemetry is absent, stale or implausible, Guardian marks the system unsafe/unknown, blocks new workloads and raises a visible warning; it must not invent a sensor value or claim that a software shutdown guarantees cooling.

## Layered design

Kernel hardware drivers and firmware → read-only telemetry adapters → freshness/plausibility validator → deterministic policy engine → service/job admission and bounded restart. The policy engine also emits user notifications and event logs. Any privileged OS maintenance action uses a separate reviewed broker; AURA AI can only query a read-only status API.

Telemetry adapters read a versioned allowlist of kernel/system interfaces: temperature channels with sensor identity and units, battery/charger status, thermal zone trip points, throttling state, CPU/memory/storage pressure, service health and active workload budgets. Each sample includes monotonic timestamp, source path/API, freshness deadline and quality state. Sampling is rate-limited and bounded.

## Policy behavior

- Admission checks reject heavy local inference, builds or simulations when required temperature, battery, charger or resource inputs are unknown or stale.
- Workloads carry CPU, memory, disk, concurrency and wall-clock limits. Enforcement is delegated to verified cgroups/systemd controls; absent enforcement, the feature remains disabled.
- Service restart is bounded by attempt count and backoff. Crash loops degrade to a stopped state with a diagnostic record, not repeated restart.
- Graceful OS shutdown may be requested through a narrow, separately reviewed OS interface after validated trigger policy. Guardian cannot write arbitrary sysfs nodes or issue hardware-control commands from the AI path.
- Watchdog interaction is disabled until ownership, timeout, reset behavior, feeds, boot-stage handoff and failure tests are documented for this exact device and kernel.
- Emergency thermal shutdown thresholds must come from validated platform/OEM policy or validated sensor characterization. AOSP Thermal HAL thresholds are not accepted as native Linux limits.

## Event log and privacy

Record policy version, telemetry source/freshness, decision, workload/service ID and action/result. Bound storage, protect the audit log from app writes, redact serials and user data, and preserve a short crash/power event trail where supported. Guardian exposes a status API, not arbitrary file access.

## Current exact-device evidence and limits

The 10 Dec 05:36 IST Android snapshot reported 51 thermal zones, 11 cooling devices and thermal HAL values with status 0; HAL threshold arrays were visible. AOSP documents that HAL temperatures may be severity/guardbanded and are not necessarily raw physical temperatures. Kernel modules included mtk_wdt; /dev/watchdog0 was root-only and was not opened. pstore existed but was inaccessible to the read-only diagnostic. These observations describe Android only and do not establish Linux driver behavior, native sensor freshness, throttling, emergency shutdown or watchdog ownership.

The host-only supervisor has disabled default safety actions, injected launcher/action interfaces and 18 passing unit tests. It is not Guardian, does not enforce cgroups, run as PID 1, read device sensors, terminate real phone services, feed a watchdog or power off a handset. The combined 98/98 test result is mock/host evidence only.

## Acceptance gates

1. Map each sensor to the exact kernel/DT provider, unit, calibration, freshness and valid range.
2. Validate thermal trip, cooling and battery behavior under controlled and independently monitored conditions.
3. Prove resource controls at OS level and fail closed when unavailable.
4. Test stale/disconnected/implausible telemetry, daemon crash and service crash-loop injection.
5. Establish a reviewed shutdown policy and confirm reboot/poweroff behavior with recovery readiness.
6. Validate watchdog configuration/ownership and fault recovery before enabling any feed.
7. Security-review the privileged API and ensure apps/LLM cannot invoke raw hardware controls.

Until those gates pass, no experimental high-load physical boot should rely on Guardian as a safety net.

## Phase 28A.1.2 policy model status - 10 December 2026

Source: `18_AURA_Guardian/aura_guardian/policy.py`. The host model blocks new work when the device thermal policy is unvalidated or any required sensor is absent, stale, implausible, or marked synthetic/fallback. It separates warning and critical decisions only when test thresholds are explicitly supplied. It performs no hardware write, poweroff, reboot, watchdog action, or service restart.

For CPH2411, production thresholds and sensors remain unvalidated; exact `.640` zone/provider mapping is open and the board NTC has a 25 C initialization path. This prototype provides no physical boot protection and is not the device Guardian daemon.
