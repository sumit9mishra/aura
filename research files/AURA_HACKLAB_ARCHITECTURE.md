# AURA HackLab — Application and Defensive Security Architecture

**Status:** design; no production app or active scanner is implemented.  
**Detailed baseline:** [Cybersecurity architecture](AURA_CYBERSECURITY_ARCHITECTURE.md) and [permission/safety model](AURA_PERMISSION_AND_SAFETY_MODEL.md).

## App isolation

AURA HackLab is a separate application from AURA Trade: separate icon, launcher, settings, process, permission grants, private storage, database and audit trail. Provisional package ID com.aura.hacklab is not final. Shared AURA AI access is through a narrow typed API; HackLab cannot read Trade's broker credentials, portfolio or order methods.

The workflow is: HackLab UI → API → case and authorization records → scope/method/time policy → independent capability broker → sandboxed analysis worker → evidence/findings store → remediation and retest. An append-only audit records each job; the AI explanation interface is separately scoped and read-only.

## Capability areas

Linux security and hardening; authorized network security; vulnerability research; Android, firmware and kernel analysis; reverse engineering; defensive monitoring; security scanning; incident response; remediation; and a reviewed security tool/skill library. Initial handset usage should focus on reports, local file analysis and defensive monitoring design. Heavy scanning, emulation and reverse engineering run on a separate workstation or isolated VM, not as privileged phone work.

## Authorization and scan lifecycle

Every active test begins with a case containing owner, authorization reference and expiry, exact assets, excluded systems, allowed methods, rate/time windows, contact, cleanup plan and evidence-handling rules. The policy broker validates scope and permission at execution time; the caller cannot broaden its own target. Public Internet targets are never default scope. Passive analysis of user-selected files is distinct from active network operations.

Lifecycle: draft → scope_review → approved → queued → running → evidence_review → remediation → retest → closed. Expired or incomplete scope blocks execution. A scan worker receives only the specific target and method capability, time/rate budget, and isolated output directory. Network egress is allowlisted to scope. Cancellation stops child processes and records partial results. Exploit validation is limited to disposable labs or explicitly authorized test targets and methods.

## Skill/tool library

Each skill/tool record pins name/version/source/revision/hash/license, purpose, preconditions, exact operations, target/scope requirements, network and filesystem effects, expected evidence, cleanup, known risk and verification. Review code and dependencies for secret exfiltration, destructive behavior, persistence, evasion, callbacks and supply-chain changes. External AI skills are inert untrusted content until reviewed and installed through a separate signed/approved process.

## Permissions and evidence

- Read-only local reports are limited to app-owned data or user-selected files.
- Network reads require the named provider or approved target grant.
- Active scan, fuzz, proxy and exploit capabilities are denied absent current scope and explicit approval.
- Root, raw radio access, persistence, credential harvesting, stealth/evasion and destructive operations are outside the app capability model.
- Evidence records include case ID, scope snapshot, tool/version/hash, start/end, source/time, requests performed and result provenance. Redact secrets and minimize captured personal data.
- Findings include severity rationale, affected asset, reproduction evidence, confidence, remediation, owner and retest state. AI-written content is marked for human review.

## AI boundary

The shared model can explain local logs, summarize evidence, draft a scan plan for review, suggest defensive remediation and identify missing authorization details. It cannot autonomously choose targets, expand scope, execute shell strings, approve a scan, alter firewall/system policy or retrieve credentials. Tool calls use typed allowlisted operations and an independent broker; prompt injection in files, banners or scan output is untrusted data.

## Acceptance gates

1. Separate package/process/storage boundary and cross-app access denial.
2. Expired, wildcard, malformed and out-of-scope grants reliably rejected.
3. Rate/time/network bounds and cancellation tested in an isolated lab.
4. Tool provenance, redaction, immutable audit and cleanup verified.
5. Dependency/skill review and signed update process established.
6. Independent security review before any active scan capability is enabled.

No active target has been scanned as part of this design; it does not authorize future scans.
