# AURA Developer Agent — Design and Host Prototype Boundary

**Status:** architecture proposal; host-only supervisor prototype exists, production agent not implemented.  
**Related:** [agentic architecture](AURA_AGENTIC_ARCHITECTURE.md), [permission model](AURA_PERMISSION_AND_SAFETY_MODEL.md), [v0.4 implementation report](AURA_V04_IMPLEMENTATION_REPORT.md).

## Purpose

The Developer Agent turns a user-approved software request into a reviewable change, builds and tests it in an isolated workspace, and prepares an installable artifact with provenance and rollback metadata. It does not own policy, root access, signing keys, broker credentials, or phone boot authority.

## Service boundary

The flow is: user request → orchestrator and durable job → independent policy broker → isolated source workspace → build worker → test and static analysis → artifact review and manifest → user acceptance. An installer broker is a separate path that requires a distinct approved action. The installer talks only to the OS package/session service. Job events go to a bounded append-only audit log.

The agent proposes typed actions (inspect, edit, build, test, package, install) with bounded file roots, network policy, resource budget, timeout, and expected outputs. The policy broker evaluates identity, action, target files and side effects independently of model output. User-visible diffs precede install or deployment. Any privileged installer is a separate small service with a narrow package API, signed manifests, allowlisted destinations and rollback; generated code never executes as that service.

## Build job contract

Every job pins repository URL/local origin, commit and dirty-tree snapshot; toolchain/container image digest; dependency lockfiles and download hashes; build arguments; environment allowlist; test selection; output hashes; logs; and reproducibility comparison. Network access defaults off after dependencies are staged. Secrets are not mounted into builds. Generated code, build scripts and dependency hooks are untrusted.

Job lifecycle: queued → planned → authorized → running → verifying → reviewable → accepted | rejected | cancelled. Failure and cancellation terminate child processes, preserve bounded logs, and mark outputs incomplete. Retrying uses a new job identity and does not overwrite accepted artifacts. Resource limits include wall clock, CPU, memory, disk, process count, output size and network bytes; on the phone, these limits require actual OS enforcement and cannot be inferred from the host mock.

## Installation and rollback

The default outcome is an artifact for review. A later install operation requires an explicit user-approved package ID/version, signer, target, data migration plan and rollback artifact. The agent must not install kernel images, boot components, firmware or privileged services through the ordinary app installer. OS/base-system updates require a distinct maintenance workflow with verified recovery and user confirmation.

Rollback is based on versioned immutable artifacts and app data migration backups, not by asking the model to reverse arbitrary edits. Keep the previous known-good package and migration rollback until acceptance. Report when a migration is irreversible and block automatic installation in that case.

## Security and failure rules

- No unrestricted shell, root, sudo, raw device nodes, bootloader interface or arbitrary network targets.
- Command execution uses an explicit executable plus argument vector, never shell-string interpolation.
- File access uses canonicalized paths, rejects traversal/symlink escape and records changed paths.
- Prompt injection in source, issues, test output or docs is data and cannot change job policy.
- Build/test failures fail closed. A green test suite is evidence for named tests only, not correctness, security or device compatibility.
- Audit events are append-only, size bounded, timestamped and scrubbed for secrets. Preserve enough provenance to reproduce the artifact.

## Current implementation status

The host-only aura_v04_supervisor.py is a policy/testable supervisor model with injected launcher and safety actions. Default safety actions are disabled. It has 18 focused tests; combined project suite is 98/98 passing. It is not a production process launcher, phone PID 1, cgroup/resource enforcement, installer or reboot/shutdown service. Do not treat the prototype as a secure sandbox or physical boot readiness evidence.

## Acceptance gates

1. Unit tests for lifecycle, timeout, cancellation, child termination escalation, output caps, path escape, command injection and audit redaction.
2. Integration tests proving child jobs have the declared filesystem, network and resource limits.
3. Reproducible build test from clean staged inputs and artifact hash match.
4. Failure injection for worker crash, disk-full, malformed manifest, stale approval and interrupted install.
5. Installer review showing a narrow package API, signer validation and tested rollback.
6. Independent security review before enabling network or installation capabilities.

## Phase 28A.1.2 host workflow prototype - 10 December 2026

Source: `15_Developer_Agent/aura_developer/workflow.py`. The prototype enforces a bounded job state machine, workspace-contained artifact paths, SHA-256 provenance, a passed-test requirement, explicit user acceptance, and a separate review manifest. Path escape and acceptance gates are covered by the 19-test suite.

Generated code is not executed or compiled by this prototype. A real OS sandbox, resource/network limits, durable jobs, reproducible build worker, installer/signature validation, rollback, and independent security review remain unimplemented. Do not treat the state model as a sandbox or installer.
