#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$ROOT/build/aura-init-qemu-system-a"
OUT="$ROOT/build/non-pid1-guard.log"
test -x "$BIN"
set +e
timeout --foreground --signal=TERM --kill-after=1s 2s "$BIN" >"$OUT" 2>&1
status=$?
set -e
if [[ "$status" -ne 125 ]]; then
  echo "NON_PID1_GUARD_FAIL status=$status" >&2
  cat "$OUT" >&2
  exit 1
fi
grep -F 'AURA_INIT=REJECT_NOT_PID1 status=125' "$OUT" >/dev/null
if grep -F 'AURA_ABORT=POWER_OFF reason=' "$OUT" >/dev/null; then
  echo 'NON_PID1_GUARD_FAIL unexpected power-off path' >&2
  exit 1
fi
echo 'NON_PID1_GUARD_PASS no mount, device-node, or power-off action'
