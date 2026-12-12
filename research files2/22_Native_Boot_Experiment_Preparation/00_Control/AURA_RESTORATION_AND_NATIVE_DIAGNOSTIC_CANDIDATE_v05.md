# AURA supervised restoration rehearsal and native diagnostic candidate v0.5

**Checkpoint:** 2026-12-12 09:26 IST\
**Restoration rehearsal:** PASS\
**Native diagnostic candidate:** source implemented; compile/QEMU acceptance NOT RUN\
**Physical AURA boot:** NO-GO; no AURA image was built, booted, or flashed.

## Restoration rehearsal results

The exact handset remained CPH2411 / OP5566L1 / MT6895 on OOS14
`CPH2411_14.0.0.640(EX01)`, Android 14, active slot `_b`. The supervised test
restored stock `boot_b`, verified stock Android startup, then restored the
previously verified Magisk-patched `boot_b` and verified real root. The only
partition written was `boot_b`, twice, as authorized. Preflight showed the
bootloader unlocked, Verified Boot orange, battery 100%, and USB power present.

| Check | Result and evidence |
|---|---|
| Exact stock `.640` boot source | 67,108,864 bytes; SHA-256 `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea` at `Recovery/OOS14_Phase2_20261208/ota_reconstructed/boot.img`. |
| Stock restore | Fastboot `Sending 'boot_b'` and `Writing 'boot_b'` both `OKAY`. Its optional `fetch:super ... unknown command` warning did not prevent the `boot_b` transfer/write. The wrapper initially reported the expected ADB disconnect as blocked; bounded read-only verification then confirmed Android boot completion, `.640`, slot `_b`, and SELinux Enforcing. |
| Known-working Magisk image | 67,108,864 bytes; SHA-256 `e9e900b4c57a52d44fb6b9fb157d3eeb8e7da10eda58eaee6a9f504f0342214f`. |
| Magisk restore | Fastboot `Sending` and `Writing 'boot_b'` both `OKAY`; wrapper returned `RESTORE_VERIFIED`. Android boot completed on `.640` / `_b`; `getenforce` returned `Enforcing`; `su -c id` returned `uid=0(root) ... context=u:r:magisk:s0`; privileged read-only `/dev/block/by-name/boot_b` SHA-256 matched the pinned Magisk image. |
| Wrapper regression tests | 22/22 passed after fixing implicit-hex Fastboot partition-size parsing and bounded retry of only the transient “no device” ADB reconnect error. Unauthorized or ambiguous states remain fatal. |
| Physical Fastboot re-entry | Earlier supervised run: user used powered-off Recovery → Advanced → Reboot to Fastboot; host detected product `k6895v1_64`. Latest user report again says Fastboot mode and product name matches, but the current host `fastboot devices` query was empty. No action was taken after that empty enumeration. |

Entry references used during the rehearsal: the [official OnePlus 10R manual](https://service.oneplus.com/content/dam/support/user-manuals/common/OnePlus_10R_5G_User_Manual_EN.pdf#page=8)
documents powered-off Power + Volume Down for Recovery. The Recovery menu
route to Fastboot was documented in the exact-device
[OnePlus 10R community recovery guide](https://droidrecovery.com/oneplus-10r-recovery-mode/)
and was physically observed during the earlier supervised run.

Raw evidence: `logs/supervised-stock-restore-live-preflight-20261212-080801IST.txt`,
`logs/restore-rehearsal-20261212T082557+0530.log`,
`logs/restore-rehearsal-20261212T083115+0530.log`, and
`logs/supervised-restore-wrapper-tests-20261212-082957IST.txt`. The latest
user-reported Fastboot screen and empty host enumeration are recorded in
`logs/supervised-fastboot-reentry-20261212T090733IST.txt`.

No `boot_a`, `vendor_boot`, `vbmeta`, `userdata`, or other partition was
written. There was no wipe, slot switch, relock, verification-disable command,
or AURA candidate boot. The latest partition hash was read immediately after
the Magisk restore; the current reported Fastboot screen prevents a fresh ADB
read at this checkpoint.

## Candidate v0.5 implementation

New, isolated source is in `candidate-v0.5/`; v0.4 and its accepted baseline
were not modified. The candidate contains:

- A static C PID 1 with no shell, fork, worker, or external command execution.
- Fail-closed thermal-policy parsing and complete runtime-zone coverage. It
  rejects unmapped, missing, unreadable, malformed, or `-40000` sentinel
  values, emits stable markers, and requests one kernel power-off on failure.
- A maximum 120-second diagnostic window, `SIGINT`/`SIGTERM` abort handling,
  and a read-only CDC ACM command set (`PING`, `STATUS`, `ABORT`).
- ConfigFS CDC ACM setup that requires one unique UDC, refuses to overwrite an
  existing AURA gadget, and requires explicitly validated USB IDs.
- QEMU-only synthetic thermal thresholds and test-only VID/PID values,
  rejected by the production policy loader.
- Host and ARM64 test source for policy rejection, thermal faults/trips,
  deadlines, command allowlisting, UDC validation, and fake ConfigFS setup.

Transfer bundle for the existing Cloud Shell, containing the C implementation,
test harness, thermal configs, README, QEMU build script, and syntax checker:
`artifacts/candidate-v0.5-source-20261212.zip`,
17,166 bytes, SHA-256
`4951216454F537E7D6FA914CA870853BEBE27E3D757C99F99BC33EA346683924`.
It has not been uploaded. A later timestamped duplicate was verified byte-for-byte
identical; use the path above as the canonical bundle. The later host-only
source-contract audit script/log remain in the local candidate directory and
are not needed by the Linux build script.

The production CPH2411 policy gate is compile-time disabled. The supplied
policy is also intentionally invalid. Actual `.640` thermal limits and a
complete sensor map are not established; existing evidence includes four
charger-zone `-40000` sentinel readings. The production policy therefore
cannot pass preflight, even if someone edits the template without changing
the compile-time gate. The real USB VID/PID is not authorized, and
native ConfigFS/MTU3 binding has not been tested. These are explicit gates, not
filled-in guesses. The code does not open a watchdog or claim independent
hardware thermal protection. If the kernel power-off syscall fails, the PID 1
marker asks the operator to hold Power + Volume Up for 10 seconds and blocks;
this power-off path is still unvalidated on the exact kernel.

## Tests and execution limits

| Test | Result |
|---|---|
| C source parsing with the installed Python `pycparser` | 3/3 translation units parsed: `aura_core.c`, `aura_init.c`, `test_candidate.c`. This is syntax-only; it does not provide type checking, linking, or runtime acceptance. Log: `candidate-v0.5/logs/host-syntax-check-20261212.txt`. |
| Source-level safety contract audit | 9/9 static assertions passed: no shell/fork/exec calls, default-off production policy gate, bounded runtime, abort path, USB command allowlist, no watchdog use, blocked production template, QEMU fixture separation, and fault-injection case presence. This does not execute the C implementation. Log: `candidate-v0.5/logs/source-contract-audit-20261212.txt`. |
| Cloud transfer bundle integrity | All 10 files in the canonical build bundle match their local SHA-256 values (10/10). This verifies packaging only; the bundle has not been uploaded. Log: `candidate-v0.5/logs/bundle-integrity-check-20261212.txt`. |
| Native GCC/Clang build | Not run: no Windows GCC/Clang or AArch64 compiler is available. |
| WSL build | Blocked before launch: `wsl.exe -l -q` returned `Wsl/E_ACCESS_DENIED`; no repeated WSL attempts were made. |
| ARM64/QEMU test suite | Not run. The pre-existing Cloud Shell screen shows the authorized ARM64 GCC and QEMU toolchain installed, but the embedded terminal focus remained reported as Chrome’s address bar. No command or source upload was submitted. No GCP resource or spend was incurred by this attempt. |
| Physical AURA candidate | Not attempted. No candidate image or initramfs was constructed. |

The complete future acceptance command is
`bash candidate-v0.5/scripts/build_and_test.sh` from the candidate directory
on the existing Cloud Shell, after safe terminal focus and source transfer are
available. It builds host and static ARM64 tests, runs the latter under
`qemu-aarch64`, checks reproducibility and audits the production PID 1 ELF.
QEMU user-mode results would validate C logic only; they would not prove boot
image merge behavior or hardware support.

## Remaining prerequisites for a first physical diagnostic boot

1. Compile with warnings-as-errors, run the host and ARM64/QEMU suite, resolve
   any failures, and capture binary hashes/logs.
2. Validate the exact `.640` thermal-zone provider mapping, calibrated limits,
   battery/charger behavior, and whether the kernel power-off action works.
   Battery level/charging checks are not implemented in v0.5 and must be added
   and validated before enabling production policy. Do not boot with the
   supplied blocked policy.
3. Establish the USB gadget ConfigFS/ACM function and an assigned/approved VID/PID
   for the exact device; Android's MTU3 observation is not proof for AURA init.
4. Integrate only after validating exact stock kernel, DTB/DTBO, vendor ramdisk
   merge order, module dependencies/ABI and image structure/size. Candidate
   v0.5 is source, not an initramfs or boot image.
5. Re-establish host Fastboot communication if needed. The latest physical
   Fastboot screen was user-observed, but `fastboot devices` returned empty;
   no further handset command is justified until the transport enumerates.
6. Review the complete offline evidence and make a separate decision before
   any AURA physical boot. The restoration rehearsal authorizes stock/Magisk
   `boot_b` rehearsal only.

**Next engineering action:** obtain safe Cloud Shell terminal focus without
entering commands in the browser address bar, transfer only `candidate-v0.5/`,
then run its acceptance script and preserve the raw output. Physical AURA boot
remains blocked by the thermal/USB validations above and the separate decision
gate.
