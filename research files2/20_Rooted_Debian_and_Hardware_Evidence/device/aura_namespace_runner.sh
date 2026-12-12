#!/system/bin/sh
set -eu

ROOT=${1:?rootfs path required}
MODE=${2:-none}
shift 2
PY=/data/user/0/com.termux/files/usr/bin/python3
MOUNT_HELPER=/data/local/tmp/aura_mount_helper.py

"$PY" "$MOUNT_HELPER" private

cleanup() {
    if [ "$MODE" = runtime ]; then
        "$PY" "$MOUNT_HELPER" umount "$ROOT/data/data/com.termux/files/usr" >/dev/null 2>&1 || true
        "$PY" "$MOUNT_HELPER" umount "$ROOT/apex/com.android.i18n" >/dev/null 2>&1 || true
        "$PY" "$MOUNT_HELPER" umount "$ROOT/apex/com.android.runtime" >/dev/null 2>&1 || true
        "$PY" "$MOUNT_HELPER" umount "$ROOT/system" >/dev/null 2>&1 || true
    fi
}
trap cleanup EXIT

if [ "$MODE" = runtime ]; then
    mkdir -p "$ROOT/system" "$ROOT/apex/com.android.runtime" \
        "$ROOT/apex/com.android.i18n" "$ROOT/data/data/com.termux/files/usr"
    "$PY" "$MOUNT_HELPER" bind-ro /system "$ROOT/system"
    "$PY" "$MOUNT_HELPER" check-ro "$ROOT/system"
    "$PY" "$MOUNT_HELPER" bind-ro /apex/com.android.runtime "$ROOT/apex/com.android.runtime"
    "$PY" "$MOUNT_HELPER" check-ro "$ROOT/apex/com.android.runtime"
    "$PY" "$MOUNT_HELPER" bind-ro /apex/com.android.i18n "$ROOT/apex/com.android.i18n"
    "$PY" "$MOUNT_HELPER" check-ro "$ROOT/apex/com.android.i18n"
    "$PY" "$MOUNT_HELPER" bind-ro /data/user/0/com.termux/files/usr \
        "$ROOT/data/data/com.termux/files/usr"
    "$PY" "$MOUNT_HELPER" check-ro "$ROOT/data/data/com.termux/files/usr"
elif [ "$MODE" != none ]; then
    echo "invalid mount mode: $MODE" >&2
    exit 2
fi

if [ "${1:-}" = rootcheck ]; then
    before=$(readlink /proc/1/ns/mnt)
    /system/bin/chroot "$ROOT" /usr/bin/bash --noprofile --norc -c 'exec /usr/bin/sleep 5' \
        >/dev/null 2>&1 &
    pid=$!
    sleep 1
    status="/proc/$pid/status"
    [ -r "$status" ] || { echo "ROOTCHECK=FAIL pid-not-visible:$pid"; exit 20; }
    uids=$(awk '$1 == "Uid:" {print $2, $3, $4, $5}' "$status")
    uid_map=$(cat "/proc/$pid/uid_map" | tr '\n' ';')
    process_root=$(readlink "/proc/$pid/root")
    process_mnt=$(readlink "/proc/$pid/ns/mnt")
    context=$(cat "/proc/$pid/attr/current" 2>/dev/null || echo unavailable)
    echo "CHROOT_PID=$pid"
    echo "CHROOT_PROC_UIDS=$uids"
    echo "CHROOT_UID_MAP=$uid_map"
    echo "CHROOT_PROC_ROOT=$process_root"
    echo "CHROOT_MNT_NS=$process_mnt ANDROID_PID1_MNT_NS=$before"
    echo "CHROOT_SELINUX_CONTEXT=$context"
    [ "$uids" = "0 0 0 0" ] || { echo ROOTCHECK=FAIL-real-uid; exit 21; }
    case "$process_root" in *aura-debian-chroot-phase20) ;; *) echo ROOTCHECK=FAIL-root-path; exit 22 ;; esac
    [ "$process_mnt" != "$before" ] || { echo ROOTCHECK=FAIL-mount-namespace; exit 23; }
    wait "$pid"
    echo ROOTCHECK=PASS-real-uid0-no-userns-no-proot
    exit 0
fi

if [ "$#" -eq 0 ]; then
    echo 'namespace runner needs a command' >&2
    exit 2
fi

echo "NAMESPACE_MNT=$(readlink /proc/self/ns/mnt)"
echo "ANDROID_PID1_MNT=$(readlink /proc/1/ns/mnt)"
/system/bin/chroot "$ROOT" /usr/bin/env -i \
    HOME=/root TERM=dumb LANG=C \
    PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
    /usr/bin/bash --noprofile --norc "$@"
