#!/usr/bin/env bash
set -Eeuo pipefail
export LC_ALL=C TZ=UTC

if [[ ! -r /etc/os-release ]]; then
  echo 'Unsupported host: /etc/os-release is missing' >&2
  exit 2
fi
# shellcheck disable=SC1091
source /etc/os-release
case "${ID:-}" in ubuntu|debian) ;; *) echo "Unsupported distribution: ${ID:-unknown}" >&2; exit 2 ;; esac

available_kib="$(df -Pk "${HOME:-/tmp}" | awk 'NR==2 {print $4}')"
if [[ ! "$available_kib" =~ ^[0-9]+$ ]] || (( available_kib < 1572864 )); then
  echo 'Need at least 1.5 GiB free for the bounded tool install/build.' >&2
  exit 3
fi

if [[ "${AURA_SKIP_DEPS:-0}" != 1 ]]; then
  if ! command -v sudo >/dev/null 2>&1; then echo 'sudo is required for apt package installation.' >&2; exit 4; fi
  sudo -v
  timeout --signal=TERM --kill-after=10s 600s sudo apt-get update
  timeout --signal=TERM --kill-after=10s 900s sudo apt-get install -y --no-install-recommends \
    build-essential gcc-aarch64-linux-gnu binutils-aarch64-linux-gnu qemu-user-static \
    qemu-system-arm device-tree-compiler cpio xz-utils file python3 python3-pycparser coreutils
fi

for tool in gcc aarch64-linux-gnu-gcc qemu-aarch64 qemu-system-aarch64 dtc python3 timeout sha256sum realpath; do
  command -v "$tool" >/dev/null 2>&1 || { echo "Required tool missing: $tool" >&2; exit 5; }
done
gcc --version | head -n 1
aarch64-linux-gnu-gcc --version | head -n 1
qemu-aarch64 --version | head -n 1
qemu-system-aarch64 --version | head -n 1
dtc --version | head -n 1
echo AURA_CLOUD_DEPENDENCIES_READY=1
