# Cloud Shell build handoff

The Cloud Shell owner is currently running a separate v0.5.1 acceptance job. Do not run this bootstrap in that active terminal. For a future fresh Cloud Shell cloned from the published engineering branch, from the repository root run:

```bash
bash cloud/bootstrap/cloudshell.sh
```

The script installs only declared Debian/Ubuntu packages (unless `AURA_SKIP_DEPS=1`), checks free space, requires GCC, AArch64 GCC, QEMU user/system, `dtc`, Python and a 30-minute acceptance timeout. It produces a timestamped log and JSON summary under a temporary output directory by default. No GCP VM is created. Copy selected logs/artifacts back only after reviewing for secrets and device identifiers.

The CPH2411 DTB/DTS inputs are not bundled: the retained exact-device source/artifacts and redistribution rights require separate review. Run `cloud/tests/check_dts.sh path/to/permitted-board.dts` only when a reviewed source is supplied.
