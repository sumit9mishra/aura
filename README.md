# Project AURA

Project AURA is developing a native Linux mobile operating system and an AI assistant for the OnePlus 10R. Android-hosted Termux/PRoot experiments are development environments; they are not the native Linux goal.

## Current checkpoint — 12 December 2026

The CPH2411 is currently booted into Android on OOS14 `.640`, slot `_b`, with SELinux Enforcing. The latest ADB check was read-only. Earlier supervised stock and Magisk `boot_b` restoration rehearsals passed; current root was not rechecked in this session. No AURA native boot has been proven.

v0.5.1 source is preserved and hash-verified. Its offline static checks passed, while GCC/ARM64/QEMU runtime acceptance remains pending in the owner's active Cloud Shell. A separate v0.5.2 proposal and synthetic test extensions are isolated and uncompiled. Review [current state](AURA_CURRENT_STATE.md), [roadmap](AURA_ENGINEERING_ROADMAP.md), and [pending tasks](AURA_PENDING_TASKS.md) before resuming.

The physical model comparison is also pending: the phone has no default route/DNS, the 4B model is absent, and only the 0.6B model hash was verified. No inference was run in this session.

This repository contains reviewed AURA source, tests, build instructions, and sanitized engineering notes. The exact published paths and normalized content hashes are listed in [AURA_REPOSITORY_MANIFEST.json](AURA_REPOSITORY_MANIFEST.json). Firmware, recovery images, device dumps, raw logs, model weights, credentials, and local backups stay in the workspace. No license file is included; do not assume third-party materials are redistributed or relicensed here.

## Historical GCP preflight checkpoint (superseded 12 December 2026)

The GCP build preflight is blocked because the cached gcloud refresh grant is invalid. No cloud resources were created. A distinct pending job is identified: derive the verified Phase 19 Debian 13 ARM64 userspace, add Python and the SQLite CLI, then run a focused QEMU user-mode acceptance test. Provisioning must wait until project billing, current spend, quotas, budgets, and existing resources can be checked against the INR 5,000 cumulative ceiling.

See [the GCP preflight report](research%20files2/21_GCP_Build_Execution/00_Control/GCP_PREFLIGHT_AND_JOB_GATE.md) and its sanitized evidence files.
