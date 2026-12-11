# AURA Permission, Isolation and Approval Model

## Principals

1. **AURA OS session** owns user files and standard OS services.
2. **AURA AI** has no root, broker secret, raw device node, unrestricted shell or direct target authority.
3. **AURA Trade** owns financial state and calls only market-data, deterministic-analysis, paper-broker and scoped AI APIs.
4. **AURA HackLab** owns scopes, scan jobs, evidence and findings. It cannot call Trade order APIs or read broker secrets.
5. **OS administrator service** handles privileged changes through a narrow, authenticated system interface.

Use separate processes/packages, data dirs and databases for the two apps. Apply sandboxing supported by the final shell (e.g. portals/bubblewrap or systemd restrictions). Share identity/notifications only through explicit versioned APIs. No shared global app-secret directory.

## Capability tiers

| Tier | Examples | Default |
|---|---|---|
| Read-only local | Explain selected report/log; compute indicator | Within app-owned data or user-selected files only |
| Network read | Approved provider feed or scoped endpoint | Provider-specific grant; show destination and data policy |
| External active test | Scan, fuzz, proxy active test or exploit validation | Denied until target scope, authorization, method, time and rate are approved |
| Financial write | Paper order or strategy setting | Paper orders behind risk gates; config change confirmed and audited |
| Live broker write | Place/cancel/modify real order | Disabled by default; explicit per-order user approval and independent risk check |
| System privileged | Firewall, mount, kernel, firmware, partition or root service | Not callable by AI; separate system-admin action and explicit user approval |

## AI policy gate

Tool requests are typed proposals with app identity, purpose, resource/target, data class, risk, side effects and expiry. A separate policy broker verifies scope/grant; the caller cannot elevate its own permission. Require user approval for active scans, exports, settings changes and live orders. Use allowlisted operations instead of arbitrary shell. Treat all model/tool output as untrusted text; prompt injection cannot change policy.

AI cannot retrieve secrets, change risk limits, expand HackLab scope or place real trades. Redact broker tokens, account identifiers and sensitive packet/application data from prompts/telemetry. Trade calculations stay deterministic.

## Secrets, logs and failure behavior

- Put broker tokens in a protected service/vault or supported OS keyring, never plaintext, source, AI context or logs.
- Use per-app permissions and keys; revoke tokens on disconnect/exposure.
- Append audit records with time, user/app, scope, policy decision, source, job/order IDs and outcome; omit secret values and protect records from in-app edits.
- Fail closed on expired consent, unknown target, stale data, lost service or TLS verification failure.
- Paper, read-only broker and live-order capabilities remain distinct.

Start with no active scan and no broker credentials; add passive local review, then authorized lab scans and paper trading. Live broker and privileged OS tools are separate release gates.

## Host prototype implementation status - 10 December 2026

`13_AURA_AI_Core/aura_core/policy.py` now implements short-lived grants tied to one AURA app and exact registered capabilities, with append-only SQLite event rows. The Trade adapter exposes only a fixed-parameter paper backtest. The HackLab adapter exposes one TCP connect only when both a current explicit CIDR scope and `hacklab.tcp_diagnostic.scoped` grant are present. No live-order, root, shell, device-write, or unscoped-scan tool is registered.

This remains an in-process prototype: Python modules and SQLite triggers do not authenticate mutually untrusted OS processes or provide tamper-proof audit storage. Production needs separate service identity, authenticated narrow IPC, system sandboxing, protected audit storage, and user-consent integration. No real network probe or order was performed.
