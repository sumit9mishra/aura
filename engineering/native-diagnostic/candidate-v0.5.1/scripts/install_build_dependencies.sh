#!/usr/bin/env bash
set -Eeuo pipefail
export DEBIAN_FRONTEND=noninteractive

if ! command -v apt-get >/dev/null; then
    echo "UNSUPPORTED_PACKAGE_MANAGER expected=apt-get" >&2
    exit 2
fi
sudo apt-get update
sudo apt-get install -y --no-install-recommends \
    gcc gcc-aarch64-linux-gnu qemu-user qemu-system-arm \
    python3 file binutils coreutils curl ca-certificates xz-utils \
    gpgv debian-archive-keyring dpkg
echo "AURA_BUILD_DEPENDENCIES_READY"
