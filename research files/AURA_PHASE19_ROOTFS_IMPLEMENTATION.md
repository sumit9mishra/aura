# AURA Phase 19 — Debian ARM64 Root Filesystem

**Date:** 9 December 2026 (Asia/Kolkata)  
**Status: PASS for reproducible-build candidate and QEMU user-mode acceptance; whole-system/handset boot not tested.**

## Implemented artifact

- Debian 13 (Trixie) ARM64 `minbase`, with systemd-sysv, udev, kmod, iproute2, iputils-ping, procps, ca-certificates, usbutils, netbase, e2fsprogs and rsyslog.
- AURA directories created at `/opt/aura/{bin,etc,lib,run,share,services}`, `/etc/aura`, `/run/aura`, `/var/lib/aura`, and `/var/log/aura`.
- `/etc/aura-build` identifies `AURA_PHASE19_ROOTFS=configured-minbase`; hostname is `aura-dev`.
- Primary archive: `phase19-delivery/artifacts/debian13-arm64-configured.tar.xz` (44,479,548 bytes), SHA-256 `27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b`.
- Independent rebuild archive: [`phase19-delivery/artifacts/debian13-arm64-configured-repro.tar.xz`](phase19-delivery/artifacts/debian13-arm64-configured-repro.tar.xz); same 44,479,548-byte size and SHA-256, establishing bit-for-bit reproducibility for these two runs. Delivery hashes are in [`phase19-delivery/artifacts/SHA256SUMS`](phase19-delivery/artifacts/SHA256SUMS).
- Reproducible script uses `mmdebstrap --mode=unshare --architectures=arm64 --variant=minbase`, Debian HTTPS mirror, signed repository metadata and `SOURCE_DATE_EPOCH=0`. Exact repeat hash check is documented after the second independent build completes.

## Validation results

Saved script: [`phase19-delivery/scripts/run_rootfs_qemu_user_tests.sh`](phase19-delivery/scripts/run_rootfs_qemu_user_tests.sh). Raw output: [`../logs/AURA_Phase19_QEMUUserValidation_20261209.txt`](../logs/AURA_Phase19_QEMUUserValidation_20261209.txt).

| Check | Result |
|---|---|
| ARM64 Bash runs through QEMU user emulation + PRoot | PASS |
| AURA build marker readable in guest root | PASS |
| `dpkg --print-architecture` | `arm64` / PASS |
| `dpkg --audit` | Empty; no partially configured packages / PASS |
| Installed versions reported by `dpkg-query` | systemd/systemd-sysv 257.13-1~deb13u1; udev 257.13-1~deb13u1; kmod 34.2-2; iproute2 6.15.0-1 / PASS |
| systemd executable `--version` | PASS (257.13; QEMU/PRoot reports an unavailable host OOM-score interface and continues) |
| `udevadm --version` | PASS (257) |
| `ip -Version` | PASS (iproute2 6.15.0) |

The test environment binds no host `/sys`, `/proc`, `/home`, or `/tmp` into the ARM64 root. PRoot/QEMU user-mode tests execute binaries; they are not a QEMU system boot and cannot validate systemd PID 1, device management, hardware, device tree, stock kernel ABI, or OnePlus boot integration.

## Failed attempts retained

Earlier fakechroot/minbase attempts failed on ARM64 maintainer-script `Exec format error`; zero-byte `.tar` outputs were preserved. The first configured `unshare` attempt was stopped by a Debian package SHA-256 mismatch for `libstdc++6`; the archive was never accepted and the APT hash check was not bypassed. A repeat against `https://ftp.debian.org/debian` completed with signature/hash verification enabled. Logs under `../logs/Phase19_mmdebstrap_*` retain both failures and the successful run.

## Limits and next step

No OnePlus proprietary firmware, kernel modules, board DT or services are embedded in this generic ARM64 Debian rootfs. No full-system QEMU test using the exact stock kernel or a complete guest-kernel image was run in this phase. The host now has Debian's official `qemu-user-binfmt` package installed to support standard foreign-architecture package configuration; no WSL kernel security setting was disabled.

The archive is a generic Linux userspace artifact and is **not** an Android boot image or safe-to-boot phone image. Physical boot remains blocked by the Phase 16.2 unlock-eligibility finding and independent AVB, thermal, SELinux and recovery gates. Do not flash or boot this rootfs on the handset.

## Method references

- [Debian Trixie `mmdebstrap` manual](https://manpages.debian.org/trixie/mmdebstrap/mmdebstrap.1.en.html): documents foreign-architecture execution via QEMU user mode, the extract variant’s no-configuration behavior, and `SOURCE_DATE_EPOCH` reproducibility controls.
- [Debian BootstrapBootableSystem wiki](https://wiki.debian.org/BootstrapBootableSystem): describes using `qemu-user-binfmt` for foreign-architecture systems.
