# Project AURA Phase 10 — Access Limitations and Next Gate

**Inspection date:** 9 December 2026  
**Scope:** Record which previously inaccessible Debian-side artifacts were reached through the user-opened terminal, what remains unverified, and the safe continuation gate.

## Access result

The existing VS Code integrated terminal was a live Debian GNU/Linux 13 (trixie) WSL2 shell for user `sumit`, at `/mnt/c/AURA`, on `x86_64` kernel `6.18.58.1-microsoft-standard-WSL2`. Read-only commands could inspect both `/home/sumit/AURA` on the Linux filesystem and `/mnt/c/AURA` on the Windows-mounted project tree.

The following Linux-side paths were present and readable:

- `/home/sumit/AURA/Recovery`, including `OOS14`, `OOS14_GO`, and 19 DTB overlay files;
- `/home/sumit/AURA/kernel`, including the three source checkouts listed in the kernel provenance report;
- `/home/sumit/AURA/logs`, `/home/sumit/AURA/tools`, and the bounded-depth `device-tree`, `rootfs`, `patches`, and `firmware` trees.

No path in this Phase 10 terminal session returned an access-denied error. This resolves the prior Phase 9 access problem for the paths inspected through this route. It does not prove access from every Windows-origin WSL integration route, nor that unlisted/deeper artifacts exist.

## Exact investigation limitation

A read-only Python command intended to compare the fresh Debian-side image hashes directly with the existing `.640` partition CSV failed before performing the comparison. Exact error:

```text
SyntaxError: closing parenthesis ']' does not match opening parenthesis '('
```

The command and error are retained in the evidence log. In accordance with the Phase 10 instruction to stop the affected investigation after a command failure, the comparison was not retried. Therefore direct `.640` manifest-hash correspondence is still unknown; local SHA256SUMS verification and byte-length agreement with Phase 9 records are not a substitute for that comparison.

The Phase 10 output also showed blank `git remote -v` results, differing from Phase 7 notes for the `.500` source tree. No network request or Git configuration change was made. That provenance discrepancy remains open; see the kernel report.

## Boundaries preserved

Phase 10 did not query ADB/Fastboot or the handset, change WSL configuration, copy or reorganize trees, touch Git state, install tools, extract payloads, run a build, or control hardware. The historical phone baseline remains the latest saved evidence, not a fresh Phase 10 observation. The incomplete vendor checkout and its 9,812 status entries were left untouched.

## Next gate

1. Review the recorded hash-comparison syntax failure and prepare a narrowly scoped read-only comparison of the already computed hashes against the existing CSV. Before execution, inspect the exact script/CSV schema and ensure the command is syntactically valid; if it fails, record the exact error and stop that comparison.
2. Resolve whether the Phase 7 `origin` information and Phase 10 empty remote list reflect different capture state without editing Git configuration or contacting a remote.
3. Separately locate an already-held, verifiable `.640` kernel source/build manifest. This remains the principal source-provenance gate.

None of these steps authorizes source repair, extraction, build, unlock, boot, flash, or partition changes. The next technical milestone is evidence closure for the stock `.640` artifacts and their build provenance; a custom boot attempt remains out of scope until the user separately authorizes the required device-changing stage.

## Evidence

- [Phase 10 Debian artifact inventory](AURA_PHASE10_DEBIAN_ARTIFACT_INVENTORY.md)
- [Phase 10 firmware reconciliation](AURA_PHASE10_OOS14_OOS14_GO_FIRMWARE_RECONCILIATION.md)
- [Phase 10 kernel source provenance](AURA_PHASE10_KERNEL_SOURCE_PROVENANCE_STATUS.md)
- [Phase 10 evidence log](../logs/AURA_Phase10_DebianArtifactInventory_20261209_1054.txt)
- [Phase 9 access and recovery findings](AURA_PHASE9_ISOLATED_WORKSPACE_AND_NEXT_GATE.md)

## Report finalization note

A post-write PowerShell readback command intended to verify report line counts and the new context section failed during parsing with the exact error `At line:2 char:435 — An empty pipe element is not allowed.` The command did not execute its checks. This was a workspace-report verification command, not a Debian inventory, device, or source command. The four report files had already been observed in the workspace listing; this failed readback was not retried.
