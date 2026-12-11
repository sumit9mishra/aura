# Project AURA

Project AURA is developing a native Linux mobile operating system and an AI assistant for the OnePlus 10R. Android-hosted Termux/PRoot experiments are development environments; they are not the native Linux goal.

This repository is intentionally limited to curated documentation and redacted evidence. Firmware, recovery images, device dumps, raw logs, model files, and credentials stay in the local workspace.

## Current engineering checkpoint

The GCP build preflight is blocked because the cached gcloud refresh grant is invalid. No cloud resources were created. A distinct pending job is identified: derive the verified Phase 19 Debian 13 ARM64 userspace, add Python and the SQLite CLI, then run a focused QEMU user-mode acceptance test. Provisioning must wait until project billing, current spend, quotas, budgets, and existing resources can be checked against the INR 5,000 cumulative ceiling.

See [the GCP preflight report](research%20files2/21_GCP_Build_Execution/00_Control/GCP_PREFLIGHT_AND_JOB_GATE.md) and its sanitized evidence files.
