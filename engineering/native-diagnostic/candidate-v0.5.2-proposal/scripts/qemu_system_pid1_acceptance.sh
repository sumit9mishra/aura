#!/usr/bin/env bash
set -Eeuo pipefail
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=0

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p build logs
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
LOG="logs/qemu-system-pid1-acceptance-${STAMP}.log"
exec > >(tee "$LOG") 2>&1

if [[ -z "${AURA_QEMU_ARM64_KERNEL:-}" ]]; then
    FETCH_LOG="build/debian-virt-kernel-fetch.log"
    if ! bash scripts/fetch_debian_virt_kernel.sh >"$FETCH_LOG" 2>&1; then
        cat "$FETCH_LOG" >&2
        exit 1
    fi
    cat "$FETCH_LOG"
    AURA_QEMU_ARM64_KERNEL="$(tail -n1 "$FETCH_LOG")"
fi
if [[ ! -r "$AURA_QEMU_ARM64_KERNEL" ]]; then
    echo "QEMU_KERNEL_MISSING path=$AURA_QEMU_ARM64_KERNEL" >&2
    exit 2
fi
command -v qemu-system-aarch64 >/dev/null || {
    echo "QEMU_SYSTEM_AARCH64_MISSING install qemu-system-arm" >&2; exit 2;
}
command -v timeout >/dev/null || { echo "TIMEOUT_COMMAND_MISSING" >&2; exit 2; }
test -x build/aura-init-qemu-system-a

echo "QEMU_SYSTEM_PID1_START=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "QEMU_VERSION=$(qemu-system-aarch64 --version | head -n1)"
echo "QEMU_KERNEL=$AURA_QEMU_ARM64_KERNEL"
sha256sum "$AURA_QEMU_ARM64_KERNEL" build/aura-init-qemu-system-a

run_case() {
    local scenario="$1" expected="$2" cmdline_case="$3"
    local expected_status="${4:-0}" timeout_sec="${5:-20}"
    local initrd="build/initramfs-${scenario}.cpio.gz"
    local serial="logs/qemu-system-${scenario}-${STAMP}.serial.log"
    python3 scripts/build_qemu_initramfs.py \
        --init build/aura-init-qemu-system-a \
        --policy config/thermal.conf.qemu-only \
        --scenario "$scenario" --output "$initrd"
    local qemu_status=0
    set +e
    timeout --signal=TERM --kill-after=2s "${timeout_sec}s" \
        qemu-system-aarch64 -M virt -cpu cortex-a57 -m 512M \
        -kernel "$AURA_QEMU_ARM64_KERNEL" -initrd "$initrd" \
        -append "console=ttyAMA0 rdinit=/init panic=-1 aura.test=${cmdline_case}" \
        -nographic -no-reboot -monitor none -serial stdio >"$serial" 2>&1
    qemu_status=$?
    set -e
    echo "QEMU_CASE=$scenario status=$qemu_status serial=$serial"
    if [[ "$qemu_status" -ne "$expected_status" ]]; then
        echo "QEMU_CASE_FAIL scenario=$scenario status=$qemu_status expected_status=$expected_status" >&2
        tail -n 35 "$serial" >&2
        return 1
    fi
    grep -F "AURA_PID1=START pid=1" "$serial" >/dev/null
    grep -F "AURA_INIT=STATIC_DEVICE_NODES_READY" "$serial" >/dev/null
    grep -F "$expected" "$serial" >/dev/null || {
        echo "QEMU_EXPECTED_MARKER_MISSING scenario=$scenario expected=$expected" >&2
        tail -n 35 "$serial" >&2
        return 1
    }
    if [[ "$scenario" == "poweroff-fail" ]]; then
        grep -F "AURA_ABORT=POWER_OFF_FAILED" "$serial" >/dev/null
    else
        grep -F "AURA_ABORT=POWER_OFF reason=" "$serial" >/dev/null
    fi
    grep -F "AURA_USB=QEMU_SERIAL_ONLY" "$serial" >/dev/null \
        || [[ "$scenario" == "overheat" || "$scenario" == "missing-temp" || "$scenario" == "bad-policy" || "$scenario" == "startup-delay" ]]
    echo "QEMU_CASE_PASS scenario=$scenario"
}

run_case healthy "AURA_ABORT=POWER_OFF reason=diagnostic_deadline_reached" none
run_case overheat "AURA_THERMAL=ABORT result=TRIP" none
run_case missing-temp "AURA_THERMAL=ABORT result=FAULT" none
run_case bad-policy "AURA_THERMAL=POLICY_REJECTED reason=board_limits_not_validated" none
run_case abort "AURA_ABORT=POWER_OFF reason=test_abort_injected" abort
run_case startup-delay "AURA_ABORT=POWER_OFF reason=initialization_or_diagnostic_deadline_reached" startup-delay
run_case signal-abort "AURA_ABORT=POWER_OFF reason=abort_requested" signal-abort
run_case poweroff-fail "AURA_ABORT=POWER_OFF_FAILED" poweroff-fail 124 8

echo "QEMU_SYSTEM_PID1_ACCEPTANCE_PASS scenarios=8"
