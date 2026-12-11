# AURA HackLab — Cybersecurity and Ethical Hacking Architecture

**AURA HackLab is an independent app** with provisional package ID `com.aura.hacklab`, its own launcher, icon, UI, settings, process, permission grants, database and audit log. It cannot access AURA Trade broker credentials, order APIs or portfolio database.

## Capability areas

Linux internals/hardening; TCP/IP, DNS, HTTP/TLS, firewalls, routing and VPNs; Android/mobile, boot/firmware and kernel security; web/API, authentication/authorization and cryptography; vulnerability research, reverse engineering, isolated malware analysis and forensics; cloud, container, dependency and infrastructure-as-code security; security scanning and analysis; threat modeling, incident response, log analysis, defensive monitoring, compliance and privacy; owned-asset audits, findings, remediation and retests.

## Scope-first active testing

Every active job requires a named scope record: asset owner and authorization reference/date; allowed IPs/domains/apps; exclusions; test time window; permitted methods; rate ceiling; contact and cleanup. The runner rejects expired/out-of-scope targets and public-internet defaults. Passive review of user-provided files is separate from active network work. Exploit validation runs only against disposable lab systems/VMs or targets explicitly authorized for that method.

Heavy scanners/reverse engineering belong on a separate Debian workstation or isolated VM. The phone app is initially a controller/report viewer, not a privileged scanner. Monitor-mode wireless work requires a known-supported adapter and explicit network authorization; Android radio state does not prove monitor-mode support.

## Reviewed skill library

Each versioned skill includes purpose, source/revision, preconditions, target/scope, tools, exact safe steps, risk, expected output, verification, cleanup, network effects, permissions and references. Review external code for credential exfiltration, destructive commands, persistence, obfuscation, callbacks and dependency/supply-chain changes before execution. Unreviewed “AI skills” are inert data.

## Agent limits

The agent can explain findings, summarize local logs, review code, draft remediation and prepare scoped scan plans. It cannot autonomously attack public IPs/accounts/devices, steal credentials, establish persistence, evade detection, encrypt data or run destructive exploitation. Active scans, exploit validation and changes to firewall/system settings require scope and user approval. Outputs and logs are treated as untrusted input.

## Complexity / blocker

Overall complexity is high. A knowledge/reporting app is feasible once a Linux shell exists; mobile packet capture, Wi-Fi monitor mode, kernel instrumentation and exploit labs require additional hardware/permissions/infrastructure. Native Linux has not booted on this device, so installation is deferred.

## Phase 28A.1.2 scoped diagnostic prototype - 10 December 2026

Source: `17_AURA_HackLab/aura_hacklab/scope.py` and `core_adapter.py`. HackLab has its own package ID, data-store path, icon, desktop-entry stub and permission list. The only active diagnostic implemented is one TCP connect to an explicit IP inside a current owner-authorized CIDR scope, limited to one request per second and audited in the app database. A separate short-lived Core capability grant is also required. Tests use a mocked connector and documentation-only IP addresses; no real scan or probe was performed.

No target scope is configured. DNS names, port enumeration, exploitation, packet capture, Android instrumentation and public targets are not enabled. The Python adapter and SQLite trigger are prototype controls, not a production security boundary; OS identity, durable audit protection, and a real GUI remain future work.
