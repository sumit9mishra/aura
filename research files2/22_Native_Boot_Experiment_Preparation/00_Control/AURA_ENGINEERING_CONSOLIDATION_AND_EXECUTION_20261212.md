# AURA engineering consolidation and execution

Date: 2026-12-12 (Asia/Kolkata)

## Checkpoint and scope

This work reconciles the current native diagnostic milestone. It did not reset the project, change the OOS14 `.640` baseline, touch the active Cloud Shell, reboot the phone, or write to the phone. The live phone state was read-only ADB; earlier restoration and root evidence remains historical evidence.

## Live handset evidence

See `../logs/aura-readonly-phone-preflight-20261212.txt`. It records CPH2411 / OP5566L1, OOS14 `CPH2411_14.0.0.640(EX01)`, Android boot complete, slot `_b`, SELinux Enforcing, battery 100% / Full / 26.2 C, and `MemAvailable=7,348,584 kB`. `/data` free space was 206,713,296 kB. The current route table had only local `rndis0` and no default route; DNS property was blank. ADB serial is deliberately omitted. Fastboot enumeration returned no device; the phone was not rebooted to check it.

The Android thermal service status was 0. Its cached temperature section reported CPU/GPU/NPU 68.297 C while the separately labeled current HAL section reported 35.881 C; current HAL battery was 26.2 C. These records are not native Linux sensor calibration or a continuous max-temperature trace. Current Android root was not checked. Prior supervised root/stock restoration evidence is not repeated as a current-session root test.

The shared-storage model directory had Qwen3-0.6B and 1.7B GGUF files. The 0.6B model SHA-256 matched the retained record `9acfc1e001311f34b4252001b626f2e466d592a42065f66571bff3790d4e1b14`. The 4B model was absent. No default route/DNS means the physical comparison did not start.

## Implementation completed

1. Preserved and verified laptop v0.5.1 archive SHA-256 `14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b`; extracted its 17-file source payload into `engineering/native-diagnostic/candidate-v0.5.1/`. Its internal manifest verifies 16 payload files. No extracted binary or boot image was added.
2. Created a separate `candidate-v0.5.2-proposal/` derived from v0.5.1; v0.5.1 and the original archive remain unchanged. The proposal rejects non-PID1 invocation before device/mount/power actions, moves abort setup earlier, counts initialization in the monotonic runtime budget, bounds poll sleep and USB response writes, checks write/close failures, bounds thermal policy input and zone scanning, rejects duplicate sensor types, and verifies/creates only standard static `/dev` nodes if devtmpfs fails. It does not create a dynamic USB tty node or invent CPH2411 temperature or battery cutoffs.
3. Expanded the isolated generic QEMU harness from five to eight scenarios: the original five plus startup-deadline overrun, signal abort, and poweroff syscall failure. These are proposal fixtures and are not runtime-tested.
4. Added deterministic `agents/engineering_assistant/` functions for compiler/test log classification and SHA-256 comparisons, with an optional Gemini ADK no-tools reviewer. Acceptance remains deterministic. The ADK SDK/model/auth path was not run.
5. Added `cloud/` bootstrap, dependency list, candidate-selectable bounded runner, DT compile helper, JSON summaries and summary tests. No GCP resource was provisioned; active owner Cloud Shell was not accessed.
6. Extracted the Qwen comparison ZIP into a new local directory and fixed the copied harness to verify the 0.6B baseline SHA as well as file size. The original ZIP and phone models are unchanged.
7. Added root continuity/roadmap/build/GCP/task/decision docs and updated `.gitignore` / `.gitattributes` for an explicit, LF-normalized publication set. It includes reviewed v0.5.1/v0.5.2 source, Cloud and assistant code, the portable Qwen harness, Phase 21 GCP preflight evidence, Phase 20 chroot source, and the restoration wrapper/tests. It excludes images, firmware, model weights, raw phone logs, local backups, and unrelated research. The previous `.gitignore` backup hash was verified before replacement; see local `.aura-local-backups/` (excluded from publication).

## Local test matrix

| Test | Result | Limit |
|---|---|---|
| Deterministic assistant unit tests | 6/6 pass | Python 3.13.5; synthetic text/files only |
| Qwen harness unit tests | 8/8 pass; latest logged rerun 0.652 s | Host mocks only; no model inference or Android API test |
| Cloud JSON-summary tests | 2/2 pass | Synthetic pass/fail logs and artifact |
| v0.5.1 pycparser syntax variants / source-contract audit | 4/4 and 15/15 pass | Static checks only; no GCC type checking or linking |
| v0.5.1 initramfs builder | 5/5 scenarios; deterministic repeat pass | CPIO structure only; no QEMU execution |
| v0.5.2 proposal syntax / source-contract audit | 4/4 and 19/19 pass | Static checks only; no GCC type checking or linking |
| v0.5.2 initramfs builder | 8/8 scenarios; deterministic repeat pass | CPIO structure only; no QEMU execution |
| Bash `-n` | 11/11 Cloud and candidate scripts pass | Syntax only |
| Source/archive manifests | v0.5.1 16/16, v0.5.2 18/18, ZIP SHA matches | Integrity only |
| Publication scanner / manifest | 100 files scanned, 0 findings; 100 content hashes | Repository manifest excludes its own hash |

Windows host has no GCC, Clang, AArch64 GCC, QEMU user/system, or `dtc`; WSL access remains `E_ACCESSDENIED`. Therefore no C compile, ARM64 compile, QEMU runtime, or reproducibility result is claimed here. The prior v0.5.1 local evidence remains valid for its unchanged source and is recorded in the v0.5.1 report. Owner-run Cloud Shell results remain pending export.

## Candidate reconciliation

The second implementation's expected archive SHA `7aa8376cefd44b7a0ce29403d56d8e804466277017bf67476bfe6eaceb130e82` was not found in the 15 ZIP archives inventoried; central-directory names show only the laptop v0.5.1 source archive matching that candidate family. The reported independent 47/47 host, 47/47 ARM64, 8/8 QEMU, and reproducible-build totals remain external/unverified. See `engineering/native-diagnostic/IMPLEMENTATION_RECONCILIATION.md`; no implementation was silently substituted.

## Git and publication state

The base was `main` at `fd02ce0271f3d67bcdc33a13fb768e2c92ac4378`. The GitHub API confirmed `private=false` and default branch `main`. The dedicated branch `aura/engineering-consolidation-20261212` was pushed; source payload commit `30fd31585f614a21b9939dbbc9ff53c320a2e423` was confirmed by `ls-remote`. That commit changed 97 paths: 95 additions and two updates; three of the 99 curated content paths were already present unchanged on `main`. A shallow clean clone at that commit had 245 tracked files, verified all 99 manifest hashes, passed the included unit/static/builder/shell suites, and remained clean. A continuity-only follow-up adds this report and refreshes the manifest to 100 content files plus the self-excluded manifest; the final branch is checked by the linked checkout verification log. No force-push, history rewrite, or visibility change was made. Local raw logs are `../logs/aura-consolidation-revalidation-20261212.txt` and `../logs/aura-published-checkout-verification-20261212.txt`; these logs are not in the publication set.

## Native Linux status and next step

Native AURA has never booted on the CPH2411. The `.640` kernel source/module ABI, DTB/DTBO/vendor ramdisk composition, native thermal provider freshness/calibration, battery/charging policy, physical MTU3/UDC/ConfigFS behavior, native SELinux handoff, and device-specific Fastboot USB re-detection/recovery remain blockers. Production thermal policy stays disabled. No candidate is ready for physical boot.

Next engineering step: import the owner's currently running v0.5.1 Cloud Shell results without repeating them; then run the v0.5.2 proposal in a fresh, non-active Cloud Shell session with `bash cloud/builds/run_candidate_acceptance.sh` and `AURA_CANDIDATE_DIR` set to the proposal path. Do not attempt a phone boot. Separately, a Termux app-UID action is required before physical Qwen benchmarking; the current phone also needs external connectivity and the verified 4B model.
