#!/usr/bin/env bash
set -Eeuo pipefail
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=0

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p logs
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
LOG="logs/cloudshell-acceptance-${STAMP}.log"
exec > >(tee "$LOG") 2>&1
echo "AURA_CLOUDSHELL_ACCEPTANCE_START=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
if [[ "${AURA_SKIP_DEPS:-0}" != 1 ]]; then
    bash scripts/install_build_dependencies.sh
fi
python3 scripts/host_syntax_check.py
python3 scripts/source_contract_audit.py
python3 tests/test_qemu_initramfs_builder.py
bash scripts/build_and_test.sh
bash scripts/qemu_system_pid1_acceptance.sh
echo "AURA_CLOUDSHELL_ACCEPTANCE_PASS"
