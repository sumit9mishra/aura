# AURA pending tasks and dependencies

Updated: 2026-12-12. Completed items stay in historical reports; this register lists remaining work.

| Priority | Task | Owner | Dependency / evidence to close |
|---:|---|---|---|
| P0 | Import owner-run v0.5.1 Cloud Shell results | Owner supplies exported log/artifacts | Verify source ZIP hash, tool versions, exit status, tests and output hashes; do not repeat successful run |
| P0 | Compile and run v0.5.2 proposal | Engineering | Fresh Linux session, GCC `-Werror`, 8 QEMU serial cases, non-PID1 test, all fault checks; source currently uncompiled |
| P0 | Obtain independent v0.5.1 archive | Owner / engineering | Archive must match SHA-256 `7aa8376c…eaceb130e82`; then compare source/tests and review ConfigFS/non-PID1/deadline/abort/USB failure changes |
| P1 | Finish GitHub engineering branch publication | Engineering | Local branch exists and 100 paths (99 manifest files plus manifest) are staged from the reviewed allowlist; scan and remote branch query passed. Review staged diff, commit, push without force, then verify remote and a clean checkout. Repository visibility is not yet established. |
| P1 | Exact `.640` kernel/module source crosswalk | Engineering | Determine exact source revision, modules, symbol CRCs, DT provider graph; `.500` source cannot establish `.640` ABI |
| P1 | Native thermal and sample-age contract | Engineering | Sensor mapping/calibration/units/freshness/thresholds from exact evidence; do not reuse Android cached values or guessed limits |
| P1 | Native battery/charging telemetry contract | Engineering | Exact power-supply nodes/units/charging state and evidence-based startup policy; no assumed cutoff threshold |
| P1 | Native USB diagnostic integration | Engineering | MTU3/UDC, ConfigFS, VID/PID, endpoint node and host re-detection validated for CPH2411 |
| P1 | Boot image/vendor ramdisk/module integration | Engineering | Exact `.640` boot/vbmeta/vendor_boot/DTB/DTBO layout and module dependencies; AURA image remains unbooted |
| P1 | Physical Fastboot USB re-detection and recovery readiness | Owner present | Device state, host transport, physical button path, exact stock restoration artifact and bounded abort evidence |
| P2 | Rooted Debian external DNS/HTTPS probes | Owner reconnects phone network | Re-run only these probes in retained chroot; no networking resets |
| P2 | Qwen3-0.6B vs 4B phone benchmark | Owner / engineering | Current no-route/DNS; 4B absent; require Termux UID CLI, official hash, fresh monitor state and one supervised session |
| P2 | Gemini ADK smoke run | Engineering | Optional package and configured authorized model/auth; deterministic suite passes, ADK path unexecuted, no automatic spend |
| P3 | Separate HackLab and Trade apps | Product / engineering | Native OS services, separate app identity/permissions/data; no real orders or unauthorized scans |
| P3 | AirLLM, Developer Agent, Guardian extensions | Engineering | Must not delay native Linux objective; permission-limited and testable interfaces |
