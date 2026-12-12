# Native diagnostic candidate reconciliation

Updated: 2026-12-12

## Inputs kept separate

| Input | Identity | State |
|---|---|---|
| Laptop Codex v0.5.1 source archive | `candidate-v0.5.1-source-20261212.zip`, SHA-256 `14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b` | Present and hash-verified; source-only mirror is `candidate-v0.5.1/` |
| Independent v0.5.1 implementation | Expected SHA-256 `7aa8376cefd44b7a0ce29403d56d8e804466277017bf67476bfe6eaceb130e82` | Archive not found in the 2,824-file / 52,424,526,073-byte workspace inventory; reported external test totals are not locally reproducible without the source |

The laptop implementation was not overwritten. The independent implementation is not substituted by inference. Comparison remains blocked until the second source archive is supplied or located.

## Reviewed v0.5.1 areas

- USB gadget setup rejects absent, ambiguous, invalid, and oversized UDC names before binding and refuses an existing gadget name.
- Production thermal policy is compile-time disabled and the checked-in CPH2411 policy remains blocked. QEMU test thermal data is separate.
- Policy parsing already rejects unmapped/missing sensors and the `-40000` sentinel. Its source did not limit total policy-file bytes, repeated thermal-zone type names, or total scanned zones.
- Main PID 1 already had a fixed runtime deadline after startup. Setup, policy load, first sensor sampling, USB gadget setup, and tty open happened before that clock began.
- Signal handlers were installed only after console setup and PID1 checking. Invoking the executable as a non-PID1 process attempted power-off; if denied it could remain paused indefinitely.
- The USB tty was opened nonblocking with a retry window, but response/ready writes were unchecked and write-all did not bound backpressure. ConfigFS attribute writes looped partial writes and ignored close errors.
- Devtmpfs failure logged that static nodes should be checked but did not create or verify `/dev/console`, `/dev/null`, `/dev/zero`, or `/dev/kmsg`. Do not fabricate `/dev/ttyGS0`; its device number is kernel dependent.

## Isolated v0.5.2 proposal

`candidate-v0.5.2-proposal/` is a copy of the exact laptop v0.5.1 source, patched independently. Proposed changes:

1. Reject non-PID1 execution with status 125 before opening devices, mounting filesystems, creating device nodes, or requesting power-off.
2. Install SIGTERM/SIGINT/SIGHUP/SIGQUIT handlers before initialization and count setup time against the monotonic total runtime budget.
3. Bound the poll sleep by the remaining runtime and fail if a thermal sysfs read window exceeds the configured software sampling period.
4. Use a bounded nonblocking `aura_write_fd_bounded` helper for the USB endpoint, check ready/command response failures, and test write backpressure with a synthetic socketpair.
5. Make ConfigFS attribute writes one nonblocking bounded-size operation, verify full write and close result.
6. Cap thermal policy input at 16 KiB, cap zone scanning at 64, reject duplicate configured zone types, and add policy/duplicate tests.
7. Verify/create generic standard character device nodes if devtmpfs cannot mount. USB ACM remains fail-closed unless the real `/dev/ttyGS0` appears.
8. Expand the generic full-system QEMU suite from five to eight synthetic cases: startup-deadline overrun, SIGTERM abort, and poweroff syscall failure in addition to the original five.

These are proposed implementation changes, not an accepted build. `mount(2)`, filesystem calls, and kernel sysfs/configfs callbacks can still stall inside the kernel; post-call deadline checks are not a hard real-time guarantee. The thermal `sample_read_window_ms` measures userspace read duration only; the MT6895 provider's physical sample age is unknown without a source-backed timestamp/refresh guarantee. No device-specific sensor threshold or battery cutoff has been introduced.

## Acceptance status

- v0.5.1: prior Python syntax, source-contract, builder, and ZIP checks passed. GCC, ARM64 GCC, QEMU user-mode and full-system runtime results are pending the owner-controlled Cloud Shell export.
- v0.5.2 proposal: Python source tooling and shell syntax checks may be performed locally, but C compiler and QEMU runtime are unavailable on the laptop. No compile or QEMU pass is claimed.
- Neither candidate is approved for a physical boot. The generic QEMU kernel and fixtures do not validate the CPH2411 kernel, vendor ramdisk, DTB/DTBO, thermal calibration, USB UDC, SELinux, or LK behavior.
