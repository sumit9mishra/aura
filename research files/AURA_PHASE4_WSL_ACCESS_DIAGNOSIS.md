# Project AURA Phase 4 — WSL Access Diagnosis

**Date:** 8 December 2026 (Asia/Kolkata)  
**Scope:** Read-only Windows/WSL access checks. No WSL repair, distro change, source mutation, package installation, build, or phone command was performed.

## Finding

Debian WSL is confirmed operational in the user's existing VS Code terminal: the user ran the reviewed Phase 3 inventory script and it completed, producing a host/source log. In contrast, WSL management/launch operations issued through the assistant's PowerShell process still fail with `Wsl/E_ACCESSDENIED`, and both WSL network paths remain denied. The evidence isolates the failure to the assistant-side access path; its underlying cause is **unknown**. No repair or configuration change was needed for the user's existing shell to run the inventory.

## Recorded checks

| Read-only check | Result | Confidence |
|---|---|---|
| `wsl.exe --status` | `Access is denied. Error code: Wsl/E_ACCESSDENIED`; exit `-1` | High; reproduced in this session |
| `wsl.exe --list --verbose` | Same access-denied result; exit `-1` | High; reproduced |
| `wsl.exe --distribution Debian --exec /bin/true` | Same access-denied result; Debian launch could not be tested | High; reproduced |
| Same WSL management commands through `cmd.exe` | Same error in prior read-only check | High; recorded in session evidence |
| User-run `AURA_Phase3_OfflineInventory.sh` from VS Code Debian terminal | Completed successfully; logged Debian, resource, tool, and source-repository state | High; output saved in workspace |
| `wsl.exe --version` | WSL `3.0.5.0`, kernel `6.18.58.1-1`, WSLg `1.0.79`, Windows `10.0.26300.9974` | High; command succeeded |
| `Get-Service WslService` | Running; Automatic | High |
| `\\wsl.localhost\Debian\home\sumit\AURA` and `\\wsl$\Debian\home\sumit\AURA` | Both return access denied | High; reproduced |
| VS Code window | Existing integrated terminal visibly showed the Debian AURA prompt; no command was entered | Direct visual observation, limited to the moment observed |

The Windows WSL operational event log was not available, and querying Hyper-V Compute admin events returned an unauthorized-operation error. These are access limitations, not proof of a WSL subsystem fault.

## Safe next action

The existing inventory script was reviewed and has now run successfully from the user's Debian shell. It reads OS/resource/tool information, Git branch/commit/status, and named artifact existence; it does not query the phone, install packages, download source, build, or edit the source checkouts. It created the log below. Its stale path for the moved `.640` report was corrected to `research files`.

The next read-only source step is to run the new, reviewed build-input inspection script:

```bash
bash "/mnt/c/AURA/research files/AURA_PHASE4_SourceBuildInspection.sh"
```

It reads kernel build metadata, the DTB Makefile and relevant DTS headers, and searches for product/config/toolchain references. It writes one timestamped log under `C:\AURA\logs`; it does not build, download, install, edit either source checkout, or contact the phone. I cannot run it here because assistant-side WSL launches are denied and the computer-use workflow does not permit entering commands in the VS Code terminal.

Because the inventory succeeded from the existing Debian shell, no WSL repair is indicated for that path. If the assistant-side access denial needs investigation later, collect WSL diagnostics and compare the Windows/WSL/user context before changing settings or restarting services. Microsoft's guidance recommends recording Windows/WSL versions, distro details, and WSL logs; it does not identify this particular `Wsl/E_ACCESSDENIED` as having one universal fix.

## Evidence files and sources

- [Normalized Phase 4 Windows/WSL diagnostic log](../logs/AURA_Phase4_Host_WSL_Diagnostics_Normalized_20261208.txt)
- [PowerShell transcript](../logs/AURA_Phase4_Host_WSL_Diagnostics_20261208_190525.txt)
- [User-run Debian inventory log](../logs/AURA_Phase3_OfflineInventory_20261208T140943Z.txt)
- [Reviewed read-only source inspection script](AURA_PHASE4_SourceBuildInspection.sh)
- [Read-only inventory script](../scripts/AURA_Phase3_OfflineInventory.sh)
- [Microsoft WSL troubleshooting](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting)
- [Microsoft WSL troubleshooting guide and log collection](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting-guide)
