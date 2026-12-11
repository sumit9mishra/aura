# AURA GCP build preflight and job gate

**Checked:** 2026-12-12 (Asia/Kolkata)
**State:** blocked before provisioning; interactive gcloud reauthentication is required
**Cloud resources changed:** none
**Phone state changed:** none

## Authentication and project checks

- The configured gcloud project selector is present locally. The project identifier is omitted from this report.
- `gcloud auth list` returned an active cached-account marker, but Cloud API calls fail to refresh the cached credential: `invalid_grant: Bad Request`.
- A Compute Engine inventory request also reported missing `compute.instances.list`. Its empty result is not evidence that the project has no resources.
- Project lifecycle, billing link and eligibility, spend and credits, enabled APIs, quotas, budgets, and existing resource inventory remain **unknown**.
- No VM, disk, bucket, API enablement, billing change, or service-account key was created. No credential was printed or copied.
- A fresh interactive `gcloud auth login` is required before more cloud checks. A status check does not itself open a login prompt.

Raw diagnostics are retained locally in `logs/gcp-query-errors.txt` and `logs/gcp-auth-api-probe.txt`. They are not part of the public publication bundle.

## Selected pending job

Create a separate derived Debian 13 ARM64 userspace from the verified Phase 19 rootfs archive, add the missing `python3` runtime and `sqlite3` CLI, then run a new, narrow QEMU user-mode acceptance test for ARM64 execution, Python/SQLite database roundtrip, sqlite3 CLI read/write, and package-state integrity.

This does not repeat the accepted Phase 15 ARM64 initramfs suite, Phase 19 base rootfs/QEMU checks, or Phase 25 generic ARM64 PID 1 check. It does not build a kernel, rely on an unrelated device kernel, or count as independent Linux boot progress.

### Source input

- Archive: `research files/phase19-delivery/artifacts/debian13-arm64-configured.tar.xz`
- Size: 44,479,548 bytes
- SHA-256: `27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b`
- Existing Phase 19 build and acceptance scripts remain unchanged. The original archive and accepted artifacts must remain unchanged; the new output must be isolated.
- Existing package inventory records `bash` and `libsqlite3-0` present, but `python3` and the `sqlite3` CLI absent.

## Cost ceiling and bounded plan

The owner's maximum is **INR 5,000 cumulative**, including credits, storage, network, and taxes. Do not provision unless project billing eligibility and sufficient remaining headroom are verified.

Planning envelope: one Mumbai `e2-standard-2` Spot VM, maximum runtime 1 hour, 20-GiB balanced boot disk with auto-delete, no GPU, no snapshots, and at most 1 GiB result egress. Using the official rates referenced below, estimate compute at USD 0.040212, disk at USD 0.002740, Spot IPv4 at USD 0.0025, and a conservative full 1-GiB Asia egress allowance at USD 0.12. Subtotal is about USD 0.16545; with an 18% GST assumption, about USD 0.19523. At a conservative planning conversion of INR 100/USD, this is about INR 19.53. Reserve INR 100 for this run.

This is an estimate, not a hard Google Cloud billing cap. Budget alerts alone do not enforce the ceiling. If billing state or cumulative project headroom cannot be established, stop before provisioning. If checks pass, configure VM maximum runtime with termination action `DELETE`, boot disk auto-delete, enforce the egress limit, and immediately delete/release all task resources after retrieval. Do not snapshot or retain a disk.

Official references:

- [Google Cloud Spot VM pricing](https://cloud.google.com/spot-vms/pricing)
- [Google Cloud Persistent Disk pricing](https://cloud.google.com/compute/disks-image-pricing)
- [Google Cloud external IPv4 pricing](https://cloud.google.com/vpc/network-pricing)
- [Google Cloud network egress pricing](https://cloud.google.com/vpc/pricing)
- [Limit a VM's runtime](https://cloud.google.com/compute/docs/instances/limit-vm-runtime)
- [Google Cloud India VAT/GST guidance](https://docs.cloud.google.com/billing/docs/resources/vat-overview)

## Exact next step

Run `gcloud auth login` from an interactive Google Cloud SDK Shell and complete the browser account-selection flow. Do not send passwords or verification codes in chat. Then repeat read-only project, billing/spend/credits, budget, API, quota, and resource checks. Create no VM unless they verify the run remains under the INR 5,000 cumulative maximum.
