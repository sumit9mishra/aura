# AURA build and validation instructions

## v0.5.1 source

The laptop v0.5.1 portable source ZIP remains at `research files2/22_Native_Boot_Experiment_Preparation/artifacts/candidate-v0.5.1-source-20261212.zip`, SHA-256 `14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b`. A verified source-only extraction is mirrored under `engineering/native-diagnostic/candidate-v0.5.1/`; its `SHA256SUMS` verifies the extracted payload. Firmware, boot images, model weights, and phone dumps are excluded.

In a fresh Debian/Ubuntu Cloud Shell with the reviewed engineering branch available:

```bash
bash cloud/bootstrap/cloudshell.sh
```

This installs only the declared build tools if missing and runs the v0.5.1 host, cross-build, reproducibility, QEMU-user, and full-system QEMU suites with a 30-minute limit. It emits a timestamped log, JSON summary, and built-artifact hashes. It creates no VM/GPU resource.

To run deterministic assistant unit tests locally:

```powershell
python -m unittest discover -s agents/engineering_assistant/tests -v
```

To use the proposed v0.5.2 candidate after review, run its `scripts/cloudshell_acceptance.sh` only in a fresh Linux environment. The proposal adds three QEMU fault cases and a non-PID 1 guard test. It is not accepted until the full compiler and runtime logs pass; do not use it on the phone.

With a fresh copy of the repository, the common bounded runner can select that candidate explicitly:

```bash
AURA_CANDIDATE_DIR="$PWD/engineering/native-diagnostic/candidate-v0.5.2-proposal" bash cloud/builds/run_candidate_acceptance.sh
```

## Qwen comparison

The local copy is under `research files2/LLM_Readiness/benchmarks/AURA_Qwen_comparison_20261212/`. Host tests can run with:

```powershell
python -m unittest -v test_compare
```

The physical test requires the exact Termux app UID, matching native `llama-cli`, a verified 4B model SHA-256, active network/storage and thermal/memory preflight. Do not use ADB root, PRoot, chroot, or QEMU to bypass Termux app isolation. It has not been run.

## Safety

These are host/emulation instructions only. They do not authorize reboot, fastboot, partition writes, root changes, or a physical AURA boot. Preserve exact `.640` recovery artifacts and keep production thermal policy disabled.
