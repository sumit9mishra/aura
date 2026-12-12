# Rooted Debian chroot validation — acceptance closeout

**Date:** 2026-12-12 (Asia/Kolkata)\
**Milestone:** Rooted Debian chroot validation\
**Result:** Core chroot acceptance passed. External DNS and HTTPS remain blocked by unavailable phone connectivity.

## Input and device

- Input rootfs: `research files2/21_GCP_Build_Execution/artifacts/debian13-arm64-python-sqlite-20261211T235609Z.tar.xz`
- Input size: 54,315,200 bytes
- Input SHA-256: `a7c3c1c73a4067e5b406d22e0456ab0826e20828e370087bd76a68bbd1a0258e`
- Device observed during execution: CPH2411 / OP5566L1, OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, slot `_b`, kernel `5.10.198-android12-9-o-gde711a41f199`.
- `su` returned UID 0 in Magisk context; SELinux remained Enforcing. The host architecture was `aarch64`; Debian reported `arm64`.
- Debian rootfs retained on device at `/data/adb/aura-debian-chroot-phase21`. This is Android-hosted chroot execution, not an independent Linux boot. The Phase 21 archive is an input provenance label, not the name of this milestone.

## Acceptance matrix

| Requirement | Result | Evidence / detail |
|---|---|---|
| Exact phone/build and real Android root | **PASS** | Device properties, `uid=0(root)`, context `u:r:magisk:s0`; Android boot complete. |
| Phase 21 rootfs integrity | **PASS** | Local and on-device archive SHA-256 matched; on-device `xz -t` passed. |
| Native ARM64 Debian chroot, without PRoot/QEMU | **PASS** | `/system/bin/chroot` ran Debian ARM64 on the phone's `aarch64` kernel. A live Debian process showed UIDs `0 0 0 0` and its process root was the dedicated rootfs. Mount namespace was separate; no user namespace was requested. |
| Debian Bash and Python | **PASS** | Debian 13 (trixie); Python 3.13.5 executed as UID 0. |
| SQLite Python API and CLI | **PASS** | SQLite 3.46.1. API and CLI create/write/read checks passed in both cycles. |
| Persistence across exit and re-entry | **PASS** | Cycle 1 marker was read in cycle 2; the SQLite database in cycle 2 contained `('cycle1', 0)` and `('cycle2', 0)`. |
| Loopback networking/service | **PASS** | Both cycles received `AURA_PHASE21_LOOPBACK_OK:ping` from a Debian Python localhost server. |
| External DNS | **BLOCKED** | Earlier chroot attempt returned `gaierror(-3, 'Temporary failure in name resolution')`. Current phone DNS properties are blank and no usable external route exists. Not rerun because connectivity was unavailable. |
| External HTTPS | **BLOCKED** | Earlier attempt returned `URLError` caused by the same DNS failure. Not rerun because connectivity was unavailable. |
| First clean teardown | **PASS** | Corrected teardown found no chroot mounts or test processes; Android boot complete and SELinux Enforcing. An earlier checker invocation falsely matched its own `grep`; it was corrected. |
| Second setup/run/teardown | **PASS** | Setup verified and reused the retained rootfs; cycle 2 passed; final teardown found no mounts/processes. |
| Android and SELinux after experiment | **PASS** | `sys.boot_completed=1`; SELinux Enforcing; Android `thermalservice` was found. |
| Experiment staging cleanup | **PASS** | Only the three hash-verified device staging files were removed: the pushed archive and two temporary scripts. The working rootfs and its test evidence remain. |
| Native Linux boot / Android replacement | **NOT TESTED** | Chroot runs on Android's kernel and does not satisfy the native-boot objective. |

## Network closeout

Read-only route inspection showed only `192.168.89.0/24 dev rndis0` in the main table, a dummy-interface default route in the Android policy table, blank `net.dns1`/`net.dns2`, and `ip route get 1.1.1.1` returned `RTNETLINK answers: Network is unreachable`. No network settings were changed. DNS/HTTPS remain the only acceptance checks blocked on connectivity; do not rerun the already-passed chroot, Python, SQLite, persistence, or loopback checks.

## Transcript and closeout evidence

- Byte-for-byte recovered transcript: `logs/rooted-debian-chroot-validation-transcript-20261212T061416IST.txt`
- Transcript size: 16,980 bytes
- Transcript SHA-256: `a6b04dd638580843ddae23ce6fa84fb3c033c64e6ccf4e546bcc3ccf3e62ef11`
- The original NTFS alternate data stream was preserved and rechecked at the same 16,980-byte length and SHA-256.
- Final route, Android, teardown, and cleanup evidence: `logs/rooted-debian-chroot-closeout-20261212T064323-IST.txt`.

The transcript is an execution record and includes early host-wrapper/test-harness errors followed by corrected checks. In particular, an earlier `xz` message printed `PASS` while the archive was absent; it is superseded by the subsequent verified on-device hash and fail-closed `xz -t`. The network wrapper's `CYCLE_RESULT=network:PASS` is not an external-network pass: its DNS and HTTPS lines both report `BLOCKED`.

## Remaining failure

The phone has no usable route to the public test address and no DNS server configured. External DNS and HTTPS therefore remain unverified/blocked. Once the owner restores normal phone connectivity, run only those two probes inside this same retained chroot. Do not reinstall Debian or repeat the passed acceptance tests.
