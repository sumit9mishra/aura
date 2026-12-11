# AURA GCP build preflight and job gate

**Updated:** 2026-12-12 (Asia/Kolkata)
**State:** authenticated; blocked before provisioning by project/IAM visibility and unverifiable spend
**Cloud resources changed:** none
**Phone state changed:** none

## Authentication and access result

- Interactive `gcloud auth login` completed successfully in the browser and the CLI exited successfully. The active account and configured project identifiers are intentionally omitted from this publication.
- Authentication is now valid, but access to the selected project is insufficient for the required preflight. Read-only calls returned permission denied for project lifecycle/billing association, enabled API state, `compute.regions.get`, `compute.instances.list`, `compute.disks.list`, and `compute.addresses.list`. The empty/failed inventory results do **not** establish that the project has no resources.
- `gcloud billing accounts list` exposed one open billing account, but permission to inspect budgets and the selected project's billing association is not established. Billing eligibility, current cumulative spend, remaining trial credit, budgets, quotas, and project resource inventory remain **unknown**.
- No VM, disk, bucket, API enablement, billing change, service-account key, or other cloud resource was created. No cloud spend was incurred by this work. No credential or account identifier is included here.
- The corrected raw preflight summary is `../logs/gcp-preflight-redacted.txt`; the sanitized machine-readable evidence is `../manifests/gcp-preflight-evidence.json`. Detailed local command logs remain in this folder's `logs/` and are excluded from GitHub.

## Selected pending job and verified input

Derive an isolated Debian 13 ARM64 userspace from the already verified Phase 19 rootfs archive, add `python3` and the `sqlite3` CLI, then run a new, focused QEMU user-mode acceptance test covering ARM64 Python execution, Python/SQLite database roundtrip, sqlite3 CLI read/write, and package-state integrity.

This does not repeat accepted Phase 15 initramfs tests, Phase 19 base rootfs/QEMU checks, or Phase 25 generic ARM64 PID 1 checks. It does not build an unrelated kernel and does not count as independent Linux boot progress.

- Input: `research files/phase19-delivery/artifacts/debian13-arm64-configured.tar.xz`
- Size: 44,479,548 bytes
- SHA-256: `27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b`
- Existing source archive and accepted artifacts must remain unchanged; all derived outputs must be isolated.
- Existing package inventory records `bash` and `libsqlite3-0` present, with `python3` and the `sqlite3` CLI absent.

## Spending gate

The owner's cumulative ceiling is **INR 5,000**, including credits, storage, network, and taxes. Do not provision while billing association, current spend/credits, existing resources, and adequate remaining headroom cannot be verified. A budget alert is not a hard spending cap.

The earlier planning envelope (one Mumbai `e2-standard-2` Spot VM, one hour maximum, 20-GiB auto-delete balanced disk, up to 1 GiB egress, no GPU or snapshots) was only an estimate, not a hard cap. It is not approval to provision while the spending gate is unknown. If access is later fixed, recalculate against current official prices and verify all existing and residual billable resources before provisioning.

## Next executable step

Have the Google Cloud project owner or administrator verify that the authenticated identity is the intended identity and grant the minimum read-only access needed to inspect project metadata, enabled services, regional Compute quotas, Compute instances/disks/addresses, project-to-billing association, billing budgets, and cost/credit data. Then rerun the read-only preflight. Provision nothing until those checks establish sufficient headroom under INR 5,000.
