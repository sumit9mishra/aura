# AURA current engineering state

Updated: 2026-12-12 (Asia/Kolkata)

## Objective

Build an independent Linux-based mobile platform for OnePlus 10R CPH2411 / MT6895, then integrate the shared AURA assistant and two independent apps, AURA HackLab and AURA Trade. Android-hosted Termux, PRoot, chroot, and QEMU are development environments, not the final OS.

## Current verified phone observation

Read-only ADB on 2026-12-12 identified CPH2411 / OP5566L1, `CPH2411_14.0.0.640(EX01)`, Android boot complete, slot `_b`, SELinux Enforcing, battery 100% / `Full` / 26.2 C. ADB responded normally. The older resume note said the phone was in Fastboot, but the live observation in this session supersedes that stale screen report. No reboot, root command, partition access, or device write was performed in this session. Root was verified in an earlier supervised restoration rehearsal; it was not re-tested here.

Memory available was 7,348,584 kB; `/data` had 206,713,296 kB available. The only route was local `rndis0` (`192.168.163.0/24`); there was no default route and DNS property was blank. Android thermal service status was 0, but its cached section showed CPU/GPU/NPU 68.297 C while the separately labeled current HAL section showed 35.881 C; current HAL battery was 26.2 C. These differing sections are not a continuous peak trace or a native Linux safety limit.

## Established progress (from retained evidence)

- Device identity: CPH2411 / OP5566L1 / MT6895 (board `k6895v1_64`, project 21862); OOS14 `.640`, Android 14, active slot `_b` in the latest live check.
- Bootloader is unlocked and Android Verified Boot reports orange. The stock `.640` `boot_b` restoration and the known working Magisk `boot_b` restoration were physically completed and verified in the supervised rehearsal. Current Android root was not rechecked during this consolidation.
- Magisk UID 0 and SELinux Enforcing were verified in the prior rooted baseline. SELinux remains Enforcing in this session's non-root ADB observation.
- Rooted Debian ARM64 chroot, Python/SQLite, persistence, localhost, and two setup/run/teardown cycles passed on Android. External DNS/HTTPS remain blocked; this is Android-hosted userspace.
- Generic ARM64 QEMU userspace and earlier v0.4 QEMU tests passed. These do not prove MT6895 boot.
- Qwen3-0.6B inference was previously demonstrated on Android/Termux. The on-phone model still matches SHA-256 `9acfc1e001311f34b4252001b626f2e466d592a42065f66571bff3790d4e1b14`. Qwen3-1.7B is also present. No 4B comparison has been run.
- The exact laptop v0.5.1 source archive is present, verified at SHA-256 `14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b`. It has five full-system QEMU scenarios. Static/source checks passed; compiler and QEMU runtime acceptance are not established locally.
- A separate v0.5.2 proposal now exists beside v0.5.1, not in place of it. It includes PID 1/non-PID 1 separation, deadline and USB-write hardening, read-window checks, policy/zone caps, static device-node fallback, and eight synthetic QEMU cases. It has not been compiled or executed.
- The independently developed v0.5.1 archive expected at SHA-256 `7aa8376cefd44b7a0ce29403d56d8e804466277017bf67476bfe6eaceb130e82` is not present in the inventoried AURA workspace. Its reported 47/47 host, 47/47 ARM64, 8/8 QEMU, and reproducibility results remain external, unverified evidence.

## Current blocked items

- Native AURA has never physically booted. Exact `.640` kernel source is not the retained source baseline: the clean OnePlus source is `.500`. Board thermal calibration, battery/charging policy, USB VID/PID/MTU3 behavior, vendor module/DT wiring, native SELinux handoff, and LK boot acceptance remain open.
- The 4B Qwen model is absent from the phone. The phone currently has no default route/DNS. Do not start the comparison until the model hash, native Termux CLI, fresh thermal status, and memory gates are verified in the Termux app UID.
- Local Windows has Python but no GCC, AArch64 GCC, QEMU user/system, or `dtc`; WSL remains blocked by the OS's prior `E_ACCESSDENIED`. Do not bypass it. Owner-controlled Cloud Shell was active and was left untouched.
- The GitHub repository is public (`private=false`, default branch `main`). The dedicated branch [aura/engineering-consolidation-20261212](https://github.com/sumit9mishra/aura/tree/aura/engineering-consolidation-20261212) was pushed and verified. Source payload commit: `30fd31585f614a21b9939dbbc9ff53c320a2e423`; this continuity update is a later documentation-only follow-up. The final branch checkout verifies 100 manifest-listed content hashes, the manifest itself, and all included local test suites. Firmware, images, model weights, raw phone logs, and unrelated local research were not added.

## Current work and authoritative resume

Current consolidation deliverables are the root docs in this repository, `engineering/native-diagnostic/`, `cloud/`, `agents/engineering_assistant/`, and the isolated Qwen comparison copy under `research files2/LLM_Readiness/benchmarks/`. See `AURA_PENDING_TASKS.md` for dependencies and `AURA_DECISION_REGISTER.md` for gates. For detailed chronology and raw evidence, use `research files2/context.md` and `research files2/00_Master_Control/RESUME_STATE.md`.

Do not treat v0.5.2 proposal source checks as a build pass or as physical-device readiness. Next measurable native-software step is run the v0.5.1 Cloud Shell acceptance and the proposed v0.5.2 suite in a fresh, non-active environment, then reconcile results and exact-device blockers.
