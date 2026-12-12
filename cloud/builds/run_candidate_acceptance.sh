#!/usr/bin/env bash
set -Eeuo pipefail
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=0

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
CANDIDATE="${AURA_CANDIDATE_DIR:-$ROOT/engineering/native-diagnostic/candidate-v0.5.1}"
if ! CANDIDATE="$(realpath "$CANDIDATE")"; then
  echo 'Candidate path does not resolve.' >&2
  exit 2
fi
case "$CANDIDATE" in
  "$ROOT"/engineering/native-diagnostic/*) ;;
  *) echo 'Candidate must remain under engineering/native-diagnostic/.' >&2; exit 2 ;;
esac
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
OUT="${AURA_OUTPUT_DIR:-${TMPDIR:-/tmp}/aura-$(basename "$CANDIDATE")-$STAMP}"
mkdir -p "$OUT"
LOG="$OUT/acceptance-$STAMP.log"
SUMMARY="$OUT/summary-$STAMP.json"

if [[ ! -d "$CANDIDATE/scripts" ]]; then
  echo "v0.5.1 source missing: $CANDIDATE" >&2
  exit 2
fi
for tool in gcc aarch64-linux-gnu-gcc qemu-aarch64 qemu-system-aarch64 dtc python3 timeout sha256sum; do
  command -v "$tool" >/dev/null 2>&1 || { echo "Required tool missing: $tool" >&2; exit 3; }
done

{
  echo "AURA_CLOUD_RUN_START=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  printf 'GCC=%s\n' "$(gcc --version | head -n 1)"
  printf 'ARM64_GCC=%s\n' "$(aarch64-linux-gnu-gcc --version | head -n 1)"
  printf 'QEMU_USER=%s\n' "$(qemu-aarch64 --version | head -n 1)"
  printf 'QEMU_SYSTEM=%s\n' "$(qemu-system-aarch64 --version | head -n 1)"
  printf 'DTC=%s\n' "$(dtc --version | head -n 1)"
  printf 'SOURCE_REVISION=%s\n' "$(git -C "$ROOT" rev-parse HEAD 2>/dev/null || echo unversioned)"
  printf 'SOURCE_MANIFEST_SHA256=%s\n' "$(sha256sum "$CANDIDATE/SHA256SUMS" | awk '{print $1}')"
  printf 'FREE_KIB_BEFORE=%s\n' "$(df -Pk "$OUT" | awk 'NR==2 {print $4}')"
} | tee "$LOG"

set +e
(
  cd "$CANDIDATE"
  AURA_SKIP_DEPS=1 timeout --signal=TERM --kill-after=15s 1800s \
    bash scripts/cloudshell_acceptance.sh
) 2>&1 | tee -a "$LOG"
status=${PIPESTATUS[0]}
set -e

python3 "$ROOT/cloud/tests/write_summary.py" --log "$LOG" --candidate "$CANDIDATE" \
  --output "$SUMMARY" --exit-code "$status"
echo "AURA_CLOUD_RUN_EXIT=$status" | tee -a "$LOG"
echo "AURA_CLOUD_SUMMARY=$SUMMARY" | tee -a "$LOG"
exit "$status"
