# AURA HackLab — Security Tool Inventory

Choose tools by authorized task rather than maximizing the install set. Pin trusted releases, verify signatures/checksums, review dependency manifests and isolate exploit/malware work. Nothing was installed in this investigation. Check arm64 package availability when the eventual Debian target is known.

| Tool | Task | License/terms | Linux/mobile fit | Boundary |
|---|---|---|---|---|
| Nmap | Owned asset inventory/service discovery | Nmap Public Source License; embedding/redistribution in a product may require OEM license | Linux/arm64 plausible; phone constrained by privileges, heat and network path | Explicit scope/rate; never public-range default |
| Wireshark/TShark | Capture and protocol analysis | Most Wireshark GPL-2.0-or-later; check components before redistribution | Debian desktop best; phone capture needs permissions/driver; external supported adapter may be needed | PCAPs are sensitive; capture only authorized traffic |
| OWASP ZAP | Web proxy and application tests | Apache-2.0 project | Linux desktop/VM better than phone | Passive default; active scan only with target approval |
| Burp Community | Manual web proxy testing | Proprietary free Community edition; feature/license limits | Linux desktop; Java/screen needs make phone poor | Do not capture third-party credentials/sessions |
| Metasploit Framework | Lab exploit validation | Framework core BSD-3-Clause; repository has components under other licenses; Pro is separate commercial product | Linux/arm64 possible; isolated workstation/VM recommended | Lab targets only; block unsafe modules by default |
| Ghidra | Binary reverse engineering | Apache-2.0 core; components may have separate licenses | Linux supported; Java/RAM/screen favor workstation | Analyze owned/authorized software; isolate malware samples |
| JADX | APK/DEX static analysis | GPL-3.0 project; verify exact revision before bundling | Linux Java CLI/GUI; desktop better | No repackaging/deployment without authorization |
| Frida | Dynamic instrumentation | wxWindows Library License 3.1 core; components/bindings vary | Linux and Android; some work needs instrumented/rooted target | Owned/authorized app/device only |
| MobSF | Mobile app static/dynamic analysis | GPL-3.0 main project; bundled components differ | Best on workstation/VM; heavy for phone | Dynamic tests on isolated emulator/device |
| OpenSSH | Secure admin/transfer | BSD-style OpenSSH terms | Suitable on Linux/arm64 | Key auth, host-key checks, least privilege |
| Lynis/audit tools | Local hardening checks | Check exact package licenses | Light CLI audits can fit future Linux phone | Read-only first; remediation is a separate approval |
| Trivy/Grype/Gitleaks candidates | Dependency, image and secret scans | Verify exact package/release license | Workstation best | Findings may expose secrets; no source upload without consent |

References: [Nmap license](https://nmap.org/book/man-legal), [Wireshark license](https://www.wireshark.org/download/docs/faq.html), [Metasploit Framework license](https://github.com/rapid7/metasploit-framework/blob/master/COPYING), [Ghidra notices](https://github.com/NationalSecurityAgency/ghidra/blob/master/NOTICE), [MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF), [Frida](https://github.com/frida/frida), [JADX](https://github.com/skylot/jadx), [ZAP](https://github.com/zaproxy/zaproxy).

Before shipping tools, review each transitive license, mobile permission, update source, signature/checksum and module. This is an architecture shortlist, not approval to install or redistribute.

### Likely runtime requirements

Treat these as planning constraints until a target Linux image and exact package versions are selected. Wireshark/TShark capture needs a supported capture interface/driver and narrowly granted capture privileges; packet analysis of imported PCAP files can remain unprivileged. ZAP and Burp need a Java runtime, a reachable proxy configuration and, for HTTPS inspection, an explicitly installed test CA on an owned test client. Ghidra and JADX need Java plus substantial memory and screen space, so use a workstation for GUI work. Metasploit needs its Ruby/runtime dependencies and benefits from isolated target VMs/services. Frida needs a compatible target runtime and authorized instrumentation path. MobSF dynamic analysis needs a separate emulator/device and often virtualization services. Verify each tool's current arm64 packages, license exceptions, signatures and storage needs before selecting a phone build.
