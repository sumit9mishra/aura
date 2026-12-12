#!/system/bin/sh
set -e
printf '%s\n' 'APEX mountpoints:'
grep -E ' /apex(/| )' /proc/self/mountinfo | head -n 12
ls -ldZ /apex/com.android.runtime /apex/com.android.runtime/lib64 /apex/com.android.runtime/lib64/bionic /apex/com.android.i18n/lib64 2>&1 | head -n 12