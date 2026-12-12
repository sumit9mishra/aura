# AURA v0.5.1 Compilation Repair and QEMU PID 1 Harness

**Date:** 2026-12-12\
**Status:** Source repair and portable bundle prepared; GCC/ARM64 compilation and QEMU runtime acceptance remain pending.

## Delivered

The canonical source at `candidate-v0.5/` was repaired in place. The prior
v0.5 source ZIPs and execution records were preserved. The new portable bundle
is:

- `artifacts/candidate-v0.5.1-source-20261212.zip`
- `artifacts/candidate-v0.5.1-source-20261212.sha256`
- `manifests/candidate-v0.5.1-source-manifest.json`

Archive SHA-256:

`14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b`

The ZIP contains 17 forward-slash entries, LF-normalized text, executable
permissions on shell scripts, and an internal `SHA256SUMS`. The packager
checked every payload hash, rejected backslash/absolute/traversal paths,
checked line endings, and passed ZIP CRC validation. The earlier v0.5 ZIP
`artifacts/candidate-v0.5-source-20261212.zip` remains present with SHA-256
`4951216454f537e7d6fa914ca870853bebbe27e3d757c99f99bc33ea346683924`.

## Code changes

- Fixed the cross compiler version expansion to `${CROSS}gcc`.
- Removed the unused `parsed` variable. Removed the unused line counter whose
  only use was a no-op cast.
- Replaced unchecked core path formatting with checked length arithmetic and
  copy. Thermal-zone and gadget paths use the helper.
- UDC discovery measures `d_name` before copying. A name of 128 bytes or more
  returns `usb_udc_name_too_long` before any gadget is created; an invalid or
  ambiguous controller list still fails closed.
- Replaced unchecked test path formatting with `checked_path_join`. Added
  exact-fit, one-byte-too-small, oversized-path, 127-byte UDC, and actual
  128-byte fake-UDC rejection/no-bind coverage.
- Removed the unused duplicate `qemu_policy` literal. Existing policy tests
  continue to load the checked-in QEMU fixture, so this removes no coverage.
- Reviewed remaining string formatting and copy operations: no filesystem
  path is constructed with `snprintf`; remaining formatting writes are
  bounded response/marker output, fixed small USB ID strings, or the checked
  kernel-log buffer. Sensor/policy copies are preceded by length validation.
- Kept `-Wall -Wextra -Werror -Wformat=2`, added explicit
  `-Wformat-truncation=2`, and retained stack protector, FORTIFY, and all
  existing warning flags. The production CPH2411 policy remains disabled.
- Added a test-only PID 1 build that mounts proc only, reads synthetic thermal
  files under `/tests/sys`, and emits diagnostics over QEMU serial. The build
  excludes production ConfigFS and USB controller setup.
- Added a deterministic `newc` initramfs builder and full-system scenarios
  for healthy startup/deadline shutdown, over-temperature, missing
  temperature, invalid policy, and injected abort. Each guest has a 20-second
  host timeout and saves its serial transcript.
- Added a Cloud Shell dependency installer, signed Debian ARM64 QEMU-kernel
  fetcher, and single-command acceptance runner. The Debian kernel is for
  generic QEMU `virt` only, never a CPH2411 boot artifact.

## Executed checks and evidence

| Check | Result |
|---|---|
| Initramfs builder structural tests | PASS: five scenarios, valid `newc`, repeat healthy archive byte-identical |
| Pycparser source checks | PASS: core, tests, production init, and QEMU-test init (4/4) |
| Source contract audit | PASS: 15/15 |
| Python bytecode syntax checks | PASS: four Python files |
| Bash parser (`bash -n`) | PASS: all five shell scripts using installed Git Bash |
| ZIP path, line-ending, payload hash, and CRC checks | PASS: 17 entries |
| GCC host compilation | NOT RUN: GCC unavailable on laptop |
| ARM64 GCC / QEMU user-mode | NOT RUN: tools unavailable on laptop |
| Full-system QEMU acceptance | NOT RUN: `qemu-system-aarch64` and ARM64 kernel are unavailable locally |

Local execution transcript:
`logs/v0.5.1-local-acceptance-20261212T114340-normalized.txt`. The original
capture `logs/v0.5.1-local-acceptance-20261212T114340.log` is also retained.

This is not compiler acceptance or runtime acceptance. The Python C parser is
syntax-only; the initramfs builder test uses a test-double payload and does
not boot it. No QEMU run or phone command occurred in this work.

## Execution blocker and next action

WSL returned `Wsl/E_ACCESSDENIED`. The laptop has no `gcc`,
`aarch64-linux-gnu-gcc`, `qemu-aarch64`, or `qemu-system-aarch64`. Invoking
the installed Google Cloud SDK PowerShell wrapper was denied by the local
PowerShell execution policy. That operating-system restriction was not
changed or bypassed, and no cloud VM/resource was created.

Copy the archive and adjacent `.sha256` file to the existing Cloud Shell,
then run there:

```sh
sha256sum -c candidate-v0.5.1-source-20261212.sha256 && \
unzip -q candidate-v0.5.1-source-20261212.zip && \
cd candidate-v0.5.1 && bash scripts/cloudshell_acceptance.sh
```

This runner installs the declared packages in the existing shell, runs the
source and C acceptance suites, fetches and verifies a Debian generic ARM64
QEMU kernel if none is supplied, runs the five full-system cases, propagates
any failure, and retains build and serial logs under `logs/`.

## Native-device blockers that remain

The v0.5.1 bundle does not resolve or validate CPH2411 kernel/DTB/DTBO and
vendor-ramdisk composition, Android module ABI, real device thermal limits or
sentinel policy, production USB identifiers and MTU3 behavior, native poweroff
behavior, or physical recovery with an AURA candidate. The QEMU kernel and
synthetic policy are deliberately isolated from the phone. No image was
constructed, booted, or flashed.

The next measurable engineering milestone is passing the bundled host, ARM64,
QEMU user-mode, reproducibility, and full-system QEMU suites in Cloud Shell.
Only then should the offline candidate be integrated against exact CPH2411
stock artifacts for a separate review; no physical boot is authorized by this
report.
