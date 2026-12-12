#!/system/bin/sh
set -e
f=/data/local/tmp/aura-debian13-phase19.tar.xz
sha256sum "$f"
toybox tar -tf "$f" >/dev/null
printf 'TOYBOX_XZ_TAR_LIST=PASS\n'
