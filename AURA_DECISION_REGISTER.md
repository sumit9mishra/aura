# AURA decision register

| ID | Decision | Basis | Status |
|---|---|---|---|
| D-001 | CPH2411 / MT6895 remains the primary device | Owner's stated target and retained device evidence | Active |
| D-002 | OOS14 `.640` remains the current stock baseline | Owner's established downgrade/baseline and live read-only build property | Active; do not reconsider OOS15 |
| D-003 | Native Linux is the final OS target; Android-hosted environments are development-only | Explicit project objective | Active |
| D-004 | Do not boot an AURA candidate until exact-device kernel/DT/module, thermal, USB, boot-chain and recovery gates are met and separately approved | Existing v0.4/v0.5 reports and no native physical boot evidence | NO-GO |
| D-005 | Preserve laptop v0.5.1 ZIP and independent v0.5.1 implementation separately | Distinct SHA-256 values; second archive absent locally | Active; do not replace |
| D-006 | Production thermal limits stay disabled until exact sensor identity, units, freshness and calibration are proven | Cached Android/HAL values and ODM integers are not native safety limits | Active |
| D-007 | AI assistant has no unrestricted shell, root, destructive, broker, or autonomous security execution | Owner authorization boundaries and app design | Active |
| D-008 | AURA HackLab and AURA Trade remain separate apps with independent data/permissions/settings | Product requirement | Active |
| D-009 | Cloud budget ceiling is ₹5,000 cumulative; no VM/GPU without fresh cost/billing/margin check and cleanup plan | Owner authorization | Active |
| D-010 | Current Cloud Shell belongs to the owner; no command or upload should be submitted there during their acceptance job | Owner's active use and explicit prompt | Active |
| D-011 | Qwen model comparison remains blocked until official 4B hash, connectivity, Termux UID runtime, memory and thermal checks pass | Current phone has no default route/DNS and only 0.6B/1.7B files | Active |
