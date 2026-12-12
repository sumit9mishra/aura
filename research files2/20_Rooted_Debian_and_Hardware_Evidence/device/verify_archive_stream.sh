#!/system/bin/sh
set -e
XZ=/data/user/0/com.termux/files/usr/bin/xz
"$XZ" --version | head -n1
"$XZ" -dc /data/local/tmp/aura-debian13-phase19.tar.xz | toybox tar -tf - >/dev/null
printf 'TERMUX_XZ_PIPE_TO_TOYBOX_TAR=PASS\n'
