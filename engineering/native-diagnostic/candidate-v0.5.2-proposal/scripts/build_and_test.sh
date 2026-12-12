#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
export TZ=UTC
export SOURCE_DATE_EPOCH=0

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p build logs
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"

CC="${CC:-gcc}"
CROSS="${CROSS_COMPILE:-aarch64-linux-gnu-}"
HOST_QEMU="${HOST_QEMU:-qemu-aarch64}"

COMMON=(-std=c11 -O2 -Wall -Wextra -Werror -Wformat=2 -Wformat-truncation=2 -Wshadow
        -Wconversion -Wstrict-prototypes -Wmissing-prototypes
        -fstack-protector-strong -D_FORTIFY_SOURCE=2 -fno-ident)
LINK=(-static -Wl,--build-id=none)
LOG="logs/candidate-v0.5-build-acceptance-${STAMP}.log"
exec > >(tee "$LOG") 2>&1

echo "AURA_V05_BUILD_START=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "HOST_CC=$($CC --version | head -n1)"
echo "CROSS_CC=$(${CROSS}gcc --version | head -n1)"
echo "QEMU=$($HOST_QEMU --version | head -n1)"

"$CC" "${COMMON[@]}" -DAURA_TEST_BUILD=1 \
    tests/test_candidate.c src/aura_core.c "${LINK[@]}" \
    -o build/test-candidate-host
./build/test-candidate-host config/thermal.conf.qemu-only \
    config/thermal.conf.cph2411-blocked

"$CROSS"gcc "${COMMON[@]}" -DAURA_TEST_BUILD=1 \
    tests/test_candidate.c src/aura_core.c "${LINK[@]}" \
    -o build/test-candidate-arm64-a
"$CROSS"gcc "${COMMON[@]}" -DAURA_TEST_BUILD=1 \
    tests/test_candidate.c src/aura_core.c "${LINK[@]}" \
    -o build/test-candidate-arm64-b
cmp build/test-candidate-arm64-a build/test-candidate-arm64-b
echo "REPRODUCIBILITY_PASS artifact=test-candidate-arm64"
file build/test-candidate-arm64-a
"$HOST_QEMU" build/test-candidate-arm64-a \
    config/thermal.conf.qemu-only config/thermal.conf.cph2411-blocked

"$CROSS"gcc "${COMMON[@]}" -DAURA_ENABLE_CPH2411_POLICY=0 -fno-pie -no-pie \
    src/aura_init.c src/aura_core.c "${LINK[@]}" \
    -o build/aura-init-arm64-a
"$CROSS"gcc "${COMMON[@]}" -DAURA_ENABLE_CPH2411_POLICY=0 -fno-pie -no-pie \
    src/aura_init.c src/aura_core.c "${LINK[@]}" \
    -o build/aura-init-arm64-b
cmp build/aura-init-arm64-a build/aura-init-arm64-b
echo "REPRODUCIBILITY_PASS artifact=aura-init-arm64"
file build/aura-init-arm64-a
readelf -h build/aura-init-arm64-a | grep -E 'Class:|Machine:'
if readelf -l build/aura-init-arm64-a | grep -q 'INTERP'; then
    echo "STATIC_LINK_FAIL unexpected ELF interpreter"
    exit 1
fi
if nm build/aura-init-arm64-a | grep -E '[[:space:]][TW][[:space:]]+(execve|execv|execl|system|popen|fork|vfork)(@|$)'; then
    echo "SHELL_FREE_AUDIT_FAIL process-execution symbol present"
    exit 1
fi
if grep -En '\b(fork|vfork|execve|execv|execl|system|popen)[[:space:]]*\(' \
    src/aura_init.c src/aura_core.c; then
    echo "SHELL_FREE_AUDIT_FAIL process-execution call in source"
    exit 1
fi
echo "SHELL_FREE_AUDIT_PASS no shell/exec/fork imports"

"$CROSS"gcc "${COMMON[@]}" -DAURA_ENABLE_CPH2411_POLICY=0 \
    -DAURA_QEMU_SYSTEM_TEST=1 -fno-pie -no-pie \
    src/aura_init.c src/aura_core.c "${LINK[@]}" \
    -o build/aura-init-qemu-system-a
"$CROSS"gcc "${COMMON[@]}" -DAURA_ENABLE_CPH2411_POLICY=0 \
    -DAURA_QEMU_SYSTEM_TEST=1 -fno-pie -no-pie \
    src/aura_init.c src/aura_core.c "${LINK[@]}" \
    -o build/aura-init-qemu-system-b
cmp build/aura-init-qemu-system-a build/aura-init-qemu-system-b
echo "REPRODUCIBILITY_PASS artifact=aura-init-qemu-system-arm64"
file build/aura-init-qemu-system-a
readelf -h build/aura-init-qemu-system-a | grep -E 'Class:|Machine:'
if readelf -l build/aura-init-qemu-system-a | grep -q 'INTERP'; then
    echo "STATIC_LINK_FAIL unexpected QEMU PID1 ELF interpreter"
    exit 1
fi
if nm build/aura-init-qemu-system-a | grep -E '[[:space:]][TW][[:space:]]+(execve|execv|execl|system|popen|fork|vfork)(@|$)'; then
    echo "SHELL_FREE_AUDIT_FAIL process-execution symbol in QEMU PID1"
    exit 1
fi
echo "QEMU_PID1_BUILD_PASS shell_free=1 policy_isolated=1"
bash scripts/non_pid1_guard_test.sh
echo "AURA_V05_BUILD_PASS"
sha256sum build/test-candidate-host build/test-candidate-arm64-a \
    build/aura-init-arm64-a build/aura-init-qemu-system-a
