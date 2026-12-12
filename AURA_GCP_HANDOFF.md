# AURA Cloud Shell handoff

## Current session

The owner is independently running the v0.5.1 source ZIP in the existing Cloud Shell. This agent did not use its browser, shell, credentials, or resources. Wait for the owner to export the complete log and summary; do not start a competing command in that terminal.

## Reproducible fresh-session command

After the engineering branch is pushed and remotely verified, in a new Cloud Shell session:

```bash
git clone --single-branch --branch aura/engineering-consolidation-20261212 https://github.com/sumit9mishra/aura.git aura
cd aura
bash cloud/bootstrap/cloudshell.sh
```

The local branch exists but is not yet committed or pushed. Do not clone it until its remote commit is verified. If it is unavailable, do not run a stale main-branch script; verify the current published commit first.

## Cost and resource status

- No VM, GPU, disk, IP address, or other billable GCP resource was created by this work.
- No new GCP spend was intentionally incurred here. This is not a billing export or posted-charge verification; historical trial-credit consumption, delayed charges, and current account balance remain unknown.
- Prior authorized maximum remains ₹5,000 cumulative. Check actual billing and remaining margin before any new provisioning. Budget alerts alone are not an enforced cap.
- Cloud Shell package installation is a future operator action. The bootstrap checks disk, installs pinned package names from Debian/Ubuntu repositories, and caps tool setup and test runtime.

## Build inputs / output

Input source is the laptop v0.5.1 archive with the SHA-256 recorded in `engineering/native-diagnostic/candidate-v0.5.1/SHA256SUMS`. The runner records GCC, ARM64 GCC, QEMU and `dtc` versions, process exit code, log hash and output artifact hashes. Full system QEMU uses a signed Debian generic `virt` kernel fetched by the existing candidate script; this does not validate the OnePlus kernel or hardware.

DT compilation is available only for a separately reviewed and permitted `.dts` input. No plain-text CPH2411 `.dts/.dtsi` file was found by the current workspace source scan, and retained binary device trees/proprietary firmware are excluded from publication.
