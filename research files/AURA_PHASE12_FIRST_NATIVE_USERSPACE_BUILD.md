# AURA Phase 12 — First Native ARM64 Userspace Build

**Completed:** 9 December 2026. **Result: PASS under ARM64 QEMU system emulation.** This proves executable Linux userspace, PID 1 and initramfs behaviour on QEMU virt, not OnePlus hardware compatibility. Phase 13 has not started.

## Working artifacts

Active ext4 workspace: `/home/sumit/AURA/experiments/phase12/`.

- `userspace/src/init.c`: static C PID 1 supervisor; mounts proc/sysfs/tmpfs/devpts, opens console, creates a controlling-terminal shell, reaps children and restarts the shell. It refuses initialization outside PID 1.
- `userspace/src/orphan-test.c`: controlled orphan/reaping test.
- `userspace/src/busybox`: verified Debian static ARM64 BusyBox; all requested applets checked through explicit qemu-aarch64 execution.
- `scripts/build-initramfs.sh`, `scripts/archive.py`, `scripts/run-qemu.sh` and `tests/boot.py`.
- `out/initramfs/aura-initramfs-v0.1.cpio.gz`, archive/app/input manifests, package records, QEMU kernel/config, serial logs and stock references.
- Original downloaded `.deb` files and signed APT indexes retained under `acquisition/`.

Windows review/delivery copy: [archive](phase12-delivery/aura-initramfs-v0.1.cpio.gz), [build script](phase12-delivery/scripts/build-initramfs.sh), [PID 1 source](phase12-delivery/userspace/src/init.c), [boot test](phase12-delivery/tests/boot.py), [result manifest](phase12-delivery/manifests/result.json). Build scripts run in the ext4 workspace, where the pinned BusyBox and test kernel reside. Delivery copies are review/export artifacts, not a replacement for the acquisition directory.

| Archive property | Actual result |
|---|---|
| Format | newc CPIO, gzip compression |
| Bytes | 1,638,998 |
| SHA-256 | `2d05500a851cb6674a4103f69d21421560a56fabd28ebdc81ebc1977d88d15bc` |
| Reproducibility | Two independent compiler/archive invocations produced identical hashes; also matched preliminary builds |
| Metadata | 294 entries independently parsed; sorted names, UID/GID 0, timestamp 0, executable init, symlinks and device major/minor values checked |
| Device nodes | console 5:1, null 1:3, zero 1:5, tty 5:0; QEMU ttyAMA0 204:64 |
| `/dev` handling | Preserved archive nodes; no devtmpfs or tmpfs over `/dev` |

Ordinary files/links are staged under userspace/root. Device metadata is emitted directly by the unprivileged archive generator, so host root-owned device nodes are unnecessary. `/dev/ptmx` resolves after devpts mounts.

## Dependencies and provenance

The existing Debian terminal was used after direct Windows WSL launch returned Wsl/E_ACCESSDENIED. User supplied sudo authorization in that terminal; no password was requested in chat or retained.

APT simulation preceded installation. Actual result: **53 new packages, 0 upgrades, 0 removals**, 135 MB downloaded, approximately 766 MB additional installed space. Recommended GUI/binfmt/firmware packages were excluded; no binfmt registration was performed.

Primary installed packages: gcc-aarch64-linux-gnu `4:14.2.0-1`, gcc-14-aarch64-linux-gnu `14.2.0-19cross1`, binutils-aarch64-linux-gnu and libc6-dev-arm64-cross `2.41-11cross1`, qemu-user and qemu-system-arm `1:10.0.13+ds-0+deb13u1`, with their required cross-runtime/QEMU libraries. cpio and gzip were already installed. Full actual change list: [installed packages](phase12-delivery/manifests/installed-packages.json); [primary versions](../logs/AURA_Phase12_PackageVersions.txt). No LLVM, Android platform, desktop or distribution upgrade was installed.

ARM64 inputs were downloaded using isolated APT state, Debian trixie/main signed indexes and the existing Debian archive keyring, then extracted without installing the ARM64 packages on the host:

- BusyBox `1:1.37.0-6+b9`; package SHA-256 `c833be48abfa16bc19c4966ec93e289ff1ce5d2f1476cad3a57bd105378cd15c`; binary SHA-256 `7d93682be37cf6ed46699f6fff546b80bf133cf8ec342c2d04bc23387f78bc34`.
- Separate QEMU kernel package `linux-image-6.12.117+deb13-arm64`, version `6.12.117-1`; package SHA-256 `73805585385c78e048e63fdfba66da36bab724c2cdebd96a3055a8a4f1ae287a`.

The pinned binary package is the BusyBox reproducibility input; this phase did not rebuild upstream BusyBox or recreate Debian's upstream package build configuration. BusyBox and the compiled init were checked as AArch64 ELF with no PT_INTERP segment. The cross compiler used static linking and disabled build IDs for experimental C binaries. Applet list and package/acquisition manifests preserve the exact inputs.

## Actual execution evidence

QEMU virt used Cortex-A57 emulation, two CPUs, 512 MB RAM, serial console, no guest network, no persistent disk and no host filesystem passthrough. Each test had a 120-second deadline and a finally block that terminated and waited for its QEMU process. No OnePlus kernel was passed to QEMU.

Three initial boots passed, followed by **three consecutive stricter acceptance boots** after independent archive validation. Acceptance checks include real standalone output lines rather than echoed shell commands, proc/sys access, explicit device-node metadata, zero/null operation, shell restart and orphan adoption/reaping. Serial transcript excerpt:

```text
Run /init as init process
       AURA OS v0.1 Alpha
Architecture: aarch64
Environment: Native Linux / QEMU virt test
Root filesystem: RAM-only
AURA_INIT_READY
AURA_DEV_POLICY: explicit cpio nodes; no devtmpfs mount
AURA_SHELL_STARTED generation=1 pid=128
BusyBox v1.37.0 (Debian 1:1.37.0-6+b9) built-in shell (ash)
aarch64
AURA_FS_PASS
AURA_ORPHAN pid=137 parent=1
AURA_REAP pid=137 status=5888
AURA_REAP pid=128 status=0
AURA_SHELL_RESTART
AURA_SHELL_STARTED generation=2 pid=138
AURA_RESCUE_PASS
init
AURA_SMOKE_DONE
```

Raw status 5888 is exit code 23 shifted into wait status; the adopted orphan was reaped by PID 1. The serial mount list shows rootfs, proc, sysfs, tmpfs on /tmp and /run, and devpts. It contains no devtmpfs mount. The test kernel has CONFIG_DEVTMPFS=y; testing a kernel compiled with it disabled was not done. The implementation has no devtmpfs mount call and relies on CPIO nodes, but this remains a documented difference from stock.

Full [boot 1](../logs/AURA_Phase12_QEMU_Boot1.txt), [boot 2](../logs/AURA_Phase12_QEMU_Boot2.txt), [boot 3](../logs/AURA_Phase12_QEMU_Boot3.txt), and [timestamped consolidated evidence](../logs/AURA_Phase12_Evidence_20261209T122558Z.txt).

## Iterations and limits

The initial BusyBox selector picked a 16-byte configuration file with the same basename. It was preserved as busybox-selection-error.txt; the executable was selected by exact package path and passed ELF/execution checks. The independent archive validator initially rejected dev/ptmx's runtime-created devpts target; that one valid exception was corrected. Neither issue changed stock artifacts. Final acceptance tests passed; no known defect prevents this bounded QEMU shell milestone.

This is a privileged lab rescue shell, not a secured phone release. PID 1 handling has the tested shell-exit/orphan behaviour; it is not a comprehensive production supervisor. Authentication, signal stress, long-duration reliability, phone driver initialization and secure update handling are outside this milestone. No remote shell or network exposure is included.

## Stock reference and Phase 13 boundaries

Verified stock boot bytes were read, with original boot hash checked before extraction. New `stock-reference/Image.gz`, `Image` and `stock.config` were saved; source path, in-memory gzip/IKCFG extraction method and hashes are in stock-reference.json. Original images and repositories were not modified or repacked.

The remaining target differences are substantive:

- QEMU's built-in PL011 serial path does not represent the phone's USB console. Stock CONFIG_USB_MTU3=m needs matching controller, PHY, clock, regulator and other dependencies before ACM functions can be bound. USB_CONFIGFS_ACM support alone proves no usable phone transport. Exact module closure remains unverified.
- Stock modules require their matching kernel ABI, module order, firmware and reserved memory. The .500 source remains unrelated to this successful userspace build; no .500 kernel compilation occurred.
- Stock v4 boot and platform vendor ramdisks compose differently from QEMU's single initramfs. Android init replacement, vendor module loading, selected DTBO and bootloader fixups need a controlled design before any repack.
- The stock kernel uses SELinux by default and lacks the usual bootparam disable switch. Early native-init permissions, module loading and gadget setup are not validated by Debian QEMU's policy behaviour.
- Power, thermal and charging protection must be established before a physical experiment; do not start generic vendor services, change hardware-control sysfs or bulk-load drivers.
- Locked AVB acceptance, unconfirmed temporary boot, rollback and stock recovery remain physical-device blockers. This phase authorizes none of those changes.

Recommended Phase 13: inspect the matching stock vendor-ramdisk init/module order; derive a minimal USB ACM/controller dependency closure; design early-init policy and power/thermal supervision; specify exact ramdisk composition and diagnostic fallback; review recovery and boot acceptance. Present a separate device decision before phone actions. Phase 13 has not started.

## Rebuild and retest

In the existing Debian workspace run `bash scripts/build-initramfs.sh`, then `python3 tests/boot.py`. The latter intentionally starts and terminates QEMU. For manual interaction use `bash scripts/run-qemu.sh`. These commands only target the experiment. Keep retained acquisitions/manifests alongside the sources. The archive and its validated scripts can now be reviewed without repeating firmware research.
