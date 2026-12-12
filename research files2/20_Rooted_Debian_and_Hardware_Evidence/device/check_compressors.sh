#!/system/bin/sh
printf 'ANDROID GZIP='; command -v gzip || true
printf 'ANDROID XZ='; command -v xz || true
printf 'TERMUX XZ='; ls -l /data/user/0/com.termux/files/usr/bin/xz 2>&1
printf 'TOYBOX XZ TOOLS='; toybox --list | grep -E '^(xz|gzip|gunzip)$' || true
