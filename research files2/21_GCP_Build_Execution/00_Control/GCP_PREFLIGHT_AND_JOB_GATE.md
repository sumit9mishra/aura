# AURA Phase 21 — GCP Preflight and Build Execution

- **Updated:** 2026-12-12 (Asia/Kolkata)
- **State:** PASS for the selected Debian 13 ARM64 userspace augmentation and QEMU user-mode acceptance.
- **Native Linux boot:** Not tested.
- **Phone state:** Unchanged.

This record supersedes the earlier preflight conclusion that access was insufficient. The Cloud Console and `gcloud` had different default project contexts. The command session was explicitly scoped to the Console-linked project; project and billing identifiers are omitted.

## Billing and cost guard

- Project billing was enabled. The billing console showed no posted charges for its visible periods (November 20–30 and December 1–11, 2026), and the trial credit balance was unchanged after the run. Billing data can lag; the one-hour run charge had not appeared in the latest report, so exact actual cost is not yet confirmed.
- Billing budget-list access was unavailable. No alert was treated as a spending cap.
- Conservative estimate for a one-hour `n2-standard-2`, 20-GiB balanced disk, one ephemeral IPv4 address, and up to 1 GiB of egress was **under ₹50 including an 18% tax allowance**. This estimate uses a ₹100/USD planning conversion and is not an invoice or hard provider-side cap.
- The VM had a 3,600-second maximum runtime with deletion at expiry; the boot disk was configured to auto-delete. It was manually deleted after the job completed. No GPU or snapshot was used.
- Pricing references: [Compute Engine VM pricing](https://cloud.google.com/products/compute/pricing/general-purpose), [disk pricing](https://cloud.google.com/compute/disks-image-pricing), and [network pricing](https://cloud.google.com/vpc/network-pricing). Runtime limit behavior is documented by Google Cloud [here](https://docs.cloud.google.com/compute/docs/instances/limit-vm-runtime).

## Project and resource preflight

- Active project: one; identifier intentionally omitted. Billing enabled.
- Compute Engine API was already enabled. IAP API was initially disabled, temporarily enabled for SSH tunneling, and disabled again during cleanup.
- Before provisioning: 0 Compute instances, 0 Compute disks, 0 reserved addresses; one existing VPC network. Regional `asia-south1` quota had 32 N2 CPUs free and 2,048 GiB disk quota free. `n2-standard-2` was available with 2 vCPU and 8 GiB RAM. Debian 12 image family was `READY`.
- A temporary, tag-scoped rule allowed TCP/22 from IAP and a higher-priority deny blocked other public TCP/22 traffic for the temporary VM. Both rules were deleted. No existing firewall rules were changed.
- VM settings: Debian 12 image family, `n2-standard-2`, Mumbai zone `asia-south1-a`, 20-GiB balanced boot disk with auto-delete, ephemeral external IPv4 for package egress, no service account, no OAuth scopes, project-level SSH keys blocked for this VM, maximum runtime 3,600 seconds, termination action `DELETE`.
- A temporary local Google Compute SSH key was generated for IAP access and removed after the run.

## Selected job and inputs

The job was chosen because it advances a pending ARM64 userspace deliverable without rebuilding accepted Phase 19 tests or substituting an unrelated kernel.

- Input archive: `research files/phase19-delivery/artifacts/debian13-arm64-configured.tar.xz`
- Input size: 44,479,548 bytes
- Input SHA-256: `27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b`
- The input archive hash matched before and after execution.
- Job script: `scripts/phase19_python_sqlite_acceptance.sh`
- Job script SHA-256: `d7f4908229ebb20474fb6b573bd9cad0db55e6a6ee9fb0fb9ff215d6bc630512`

## Execution and acceptance results

The verified Phase 19 Debian 13 ARM64 rootfs was extracted into an isolated work tree. Signed Debian package checks stayed enabled. `python3` and the `sqlite3` CLI were installed; the original archive was not modified.

| Check | Result |
| --- | --- |
| Rootfs package architecture | PASS — `arm64` |
| Python execution under QEMU user mode + PRoot | PASS — Python 3.13.5 |
| Python `sqlite3` create/insert/select round trip | PASS — SQLite 3.46.1 |
| `sqlite3` CLI writes to Python-created DB and reads both rows | PASS |
| `dpkg --audit` | PASS — empty |
| Package state | PASS — `python3=3.13.5-1`, `sqlite3=3.46.1-7+deb13u2`, `libsqlite3-0:arm64=3.46.1-7+deb13u2` |
| Compressed output integrity | PASS — `xz -t` |
| Original Phase 19 source hash | PASS — unchanged |

Tool versions recorded from the temporary Debian 12 build host: Google Cloud SDK 563.0.0, QEMU user-static `1:7.2+dfsg-7+deb12u18+b3`, PRoot `5.1.0-1.3`, and xz-utils `5.4.1-1+deb12u2`. The exact Debian 12 image-family revision was not pinned; the rootfs package versions and both archive hashes are recorded.

## Output and evidence

- Local derived archive (not committed; binary size is 54 MB): `artifacts/debian13-arm64-python-sqlite-20261211T235609Z.tar.xz`
- Size: 54,315,200 bytes
- SHA-256: `a7c3c1c73a4067e5b406d22e0456ab0826e20828e370087bd76a68bbd1a0258e`
- Acceptance log: `logs/phase21-arm64-qemu-user-acceptance-20261211T235609Z.log` (published after identifier/secret scan).
- VM session log with account, project, and IP values redacted: `logs/phase21-vm-session-redacted-20261211T235609Z.log`.
- Sanitized command-stage logs are in `logs/phase21-gcp-execution-redacted-*.log` and cleanup evidence is in `logs/phase21-cloud-cleanup-redacted-20261212.log`; these logs are included in the reviewed publication.
- The 54-MB binary is retained locally with its SHA-256; the GitHub research repo publishes the manifest and logs, not the large built archive.
- Machine-readable results: `manifests/gcp-preflight-evidence.json`.

## Cleanup and limits

Post-cleanup inventory verified 0 instances, 0 disks, 0 reserved addresses, no task-created firewall rules, and IAP returned to disabled. The ephemeral external address was released with the VM. No storage bucket, snapshot, persistent key, or phone state change remains.

This is ARM64 userspace execution under QEMU user emulation. It is not a QEMU system boot, a native Linux kernel boot, or a physical-device test. It does not validate OnePlus hardware, CPH2411 device trees, stock-kernel ABI, or native boot compatibility. The produced archive is a userspace package layer for later integration work, not an installable phone image.

Two setup retries did not change the project baseline: IAP service enablement succeeded on retry, and the first VM-create command was rejected because this `gcloud` requires `--no-scopes` when `--no-service-account` is specified. The corrected command created the single capped VM. No acceptance test failed.
