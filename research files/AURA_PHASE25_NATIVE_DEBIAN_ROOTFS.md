# Phase 25 — Full-system Debian ARM64 validation
Status: PASS for bounded QEMU full-system userspace boot; hardware NOT TESTED.

Built a separate test initramfs from unchanged Phase19 configured Debian tar archive, using existing Phase12 Linux6.12.117+deb13-arm64 QEMU kernel and static BusyBox. Bash /init executed as PID1, mounted proc/sysfs/devtmpfs, checked arm64 dpkg architecture and clean audit, executed systemd --version, udevadm, ip loopback query, ps and free, then powered down. Serial markers AURA_DEBIAN_PID1=1 and AURA_PHASE25_PASS; QEMU exit0; kernel Power down. systemd was not PID1. No network interface beyond QEMU loopback was tested. Generic kernel/virt platform does not validate MT6895.

Implementation: phase25-delivery/full_system_test.py. External120s process timeout, no NIC, no persistent guest disk. Archive79,081,858 bytes SHA256764f202053c2a52293cfe96b113ce77dd7c74b0b20c56d378908eeadc77b20a6. Original Phase19 archive hash checked by script before build. Prior Phase12/13/15 artifacts untouched.

An inefficient sorted compressed-tar iteration was replaced with sequential iteration. First executed boot failed because BusyBox was named aura-busybox; its applet dispatcher requires busybox basename. Failure log retained. Corrected name and fail-stop behavior; acceptance rejects any FAIL marker even if PASS appears, and requires clean powerdown, so no false pass from initial run.

Artifacts/result under phase25-delivery; logs ../logs/AURA_Phase25_QEMU_first_failure_20261209.txt and AURA_Phase25_QEMU_PASS_20261209.txt. This test archive is QEMU-only, not a phone boot candidate.

