#!/system/bin/sh
set -eu

ROOT=/data/adb/aura-debian-chroot-phase21
STAGE=/data/adb/.aura-debian-chroot-phase21.stage
ARCHIVE=/data/local/tmp/aura-debian13-phase21.tar.xz
EXPECTED_SHA=a7c3c1c73a4067e5b406d22e0456ab0826e20828e370087bd76a68bbd1a0258e
XZ=/data/user/0/com.termux/files/usr/bin/xz
ACCEPTANCE=/data/local/tmp/aura_phase21_chroot_acceptance.sh

need_root() {
    [ "$(id -u)" = 0 ] || { echo 'BLOCKED=Magisk_UID0_required'; exit 10; }
    [ "$(getenforce)" = Enforcing ] || { echo 'BLOCKED=SELinux_must_remain_Enforcing'; exit 11; }
}

preflight() {
    need_root
    [ "$(getprop ro.product.model)" = CPH2411 ] || { echo 'BLOCKED=wrong_model'; exit 12; }
    [ "$(getprop ro.product.device)" = OP5566L1 ] || { echo 'BLOCKED=wrong_product'; exit 13; }
    [ "$(getprop ro.build.display.id)" = 'CPH2411_14.0.0.640(EX01)' ] || { echo 'BLOCKED=wrong_build'; exit 14; }
    echo 'PREFLIGHT=PASS'
    echo "MODEL=$(getprop ro.product.model)"
    echo "PRODUCT=$(getprop ro.product.device)"
    echo "BUILD=$(getprop ro.build.display.id)"
    echo "ANDROID=$(getprop ro.build.version.release)"
    echo "SLOT=$(getprop ro.boot.slot_suffix)"
    echo "KERNEL=$(uname -r)"
    echo "ROOT_ID=$(id)"
    echo "ROOT_CONTEXT=$(cat /proc/self/attr/current 2>/dev/null || echo unavailable)"
    echo "SELINUX=$(getenforce)"
    echo "BOOT_COMPLETED=$(getprop sys.boot_completed)"
    echo "ARCH=$(uname -m)"
    echo 'PROOT_PROCESSES_BEGIN'
    ps -A -o PID,ARGS 2>/dev/null | grep -E '[p]root|[p]root-distro' || echo none
    echo 'PROOT_PROCESSES_END'
    echo 'NETWORK_ROUTES_BEGIN'
    ip route 2>&1 || true
    echo 'NETWORK_ROUTES_END'
    echo "ROOTFS_EXISTS=$([ -d "$ROOT" ] && echo yes || echo no)"
    echo "STAGE_EXISTS=$([ -e "$STAGE" ] && echo yes || echo no)"
    echo "ARCHIVE_EXISTS=$([ -f "$ARCHIVE" ] && echo yes || echo no)"
}

verify_rootfs() {
    [ -f "$ROOT/etc/aura-chroot-source" ] || { echo 'BLOCKED=unmanaged_existing_rootfs_preserved'; exit 15; }
    grep -F "archive_sha256=$EXPECTED_SHA" "$ROOT/etc/aura-chroot-source"
    [ "$(/system/bin/chroot "$ROOT" /usr/bin/dpkg --print-architecture)" = arm64 ]
    /system/bin/chroot "$ROOT" /usr/bin/python3 --version
    /system/bin/chroot "$ROOT" /usr/bin/sqlite3 --version | head -n 1
}

setup() {
    need_root
    if [ -d "$ROOT" ]; then
        verify_rootfs
        echo 'SETUP=PASS_VERIFIED_PHASE21_ROOTFS_REUSED'
        return
    fi
    [ ! -e "$STAGE" ] || { echo 'BLOCKED=staging_path_exists_preserved'; exit 16; }
    [ -f "$ARCHIVE" ] || { echo 'BLOCKED=verified_phase21_archive_missing'; exit 17; }
    [ -x "$XZ" ] || { echo 'BLOCKED=Termux_xz_missing'; exit 18; }
    actual=$(sha256sum "$ARCHIVE" | awk '{print $1}')
    echo "DEVICE_ARCHIVE_SHA256=$actual"
    [ "$actual" = "$EXPECTED_SHA" ] || { echo 'BLOCKED=archive_hash_mismatch'; exit 19; }
    "$XZ" -t "$ARCHIVE"
    mkdir -m 0755 "$STAGE"
    if ! "$XZ" -dc "$ARCHIVE" | /system/bin/tar -xf - -C "$STAGE"; then
        echo 'BLOCKED=archive_extraction_failed_stage_preserved'
        exit 20
    fi
    [ -r "$STAGE/etc/os-release" ] && [ -x "$STAGE/usr/bin/bash" ]
    [ -x "$STAGE/usr/bin/python3" ] && [ -x "$STAGE/usr/bin/sqlite3" ]
    [ "$(/system/bin/chroot "$STAGE" /usr/bin/dpkg --print-architecture)" = arm64 ]
    grep -F 'AURA_PHASE21_PACKAGES=python3,sqlite3' "$STAGE/etc/aura-build"
    printf 'archive_sha256=%s\nsource=Phase21 verified Debian 13 ARM64 rootfs with Python and SQLite\n' \
        "$EXPECTED_SHA" >"$STAGE/etc/aura-chroot-source"
    mkdir -p "$STAGE/var/lib/aura" "$STAGE/var/log/aura" "$STAGE/tmp"
    chmod 1777 "$STAGE/tmp"
    chmod 0700 "$STAGE/root"
    mv "$STAGE" "$ROOT"
    echo "ROOTFS_PATH=$ROOT"
    echo "ROOTFS_SIZE=$(du -sh "$ROOT" | awk '{print $1}')"
    verify_rootfs
    echo 'SETUP=PASS_PHASE21_DEBIAN13_ARM64_CHROOT_CREATED'
}

install_acceptance() {
    need_root
    [ -d "$ROOT" ] || { echo 'BLOCKED=rootfs_not_setup'; exit 21; }
    [ -f "$ACCEPTANCE" ] || { echo 'BLOCKED=acceptance_script_missing'; exit 22; }
    cp "$ACCEPTANCE" "$ROOT/root/aura_phase21_chroot_acceptance.sh"
    chmod 0700 "$ROOT/root/aura_phase21_chroot_acceptance.sh"
    echo 'ACCEPTANCE_SCRIPT_INSTALLED=PASS'
}

rootcheck() {
    need_root
    before=$(readlink /proc/1/ns/mnt)
    /system/bin/unshare -m /system/bin/sh "$0" rootcheck-inner "$ROOT" "$before"
}

rootcheck_inner() {
    need_root
    root=$1
    android_mnt=$2
    /system/bin/chroot "$root" /usr/bin/sleep 5 &
    pid=$!
    /system/bin/sleep 1
    status="/proc/$pid/status"
    [ -r "$status" ] || { echo ROOTCHECK=FAIL-process-not-visible; exit 30; }
    uids=$(awk '$1 == "Uid:" {print $2, $3, $4, $5}' "$status")
    process_root=$(readlink "/proc/$pid/root")
    process_mnt=$(readlink "/proc/$pid/ns/mnt")
    if [ -r "/proc/$pid/ns/user" ]; then
        process_user=$(readlink "/proc/$pid/ns/user")
        android_user=$(readlink /proc/1/ns/user 2>/dev/null || echo unavailable)
        user_ns_check=available
    else
        process_user=unavailable
        android_user=unavailable
        user_ns_check=unavailable_proc_interface
    fi
    echo "CHROOT_PID_UIDS=$uids"
    echo "CHROOT_PROCESS_ROOT=$process_root"
    echo "CHROOT_MOUNT_NS=$process_mnt ANDROID_PID1_MOUNT_NS=$android_mnt"
    echo "CHROOT_USER_NS=$process_user ANDROID_PID1_USER_NS=$android_user CHECK=$user_ns_check"
    [ "$uids" = "0 0 0 0" ] || { echo ROOTCHECK=FAIL-nonzero-uid; exit 31; }
    case "$process_root" in */aura-debian-chroot-phase21) ;; *) echo ROOTCHECK=FAIL-wrong-root; exit 32 ;; esac
    [ "$process_mnt" != "$android_mnt" ] || { echo ROOTCHECK=FAIL-mount-namespace; exit 33; }
    if [ "$user_ns_check" = available ]; then
        [ "$process_user" = "$android_user" ] || { echo ROOTCHECK=FAIL-user-namespace; exit 34; }
    else
        echo CHROOT_USER_NAMESPACE_MODE=unshare-m-only-no-user-namespace-requested
    fi
    kill "$pid" 2>/dev/null || true
    wait "$pid" 2>/dev/null || true
    echo ROOTCHECK=PASS-real-UID0-no-user-namespace-no-proot-or-qemu
}

run_cycle() {
    need_root
    cycle=$1
    /system/bin/unshare -m /system/bin/sh -c '
        set -eu
        root=$1
        cycle=$2
        echo "MOUNT_NAMESPACE=$(readlink /proc/self/ns/mnt)"
        echo "ANDROID_PID1_MOUNT_NAMESPACE=$(readlink /proc/1/ns/mnt)"
        /system/bin/chroot "$root" /usr/bin/env -i HOME=/root TERM=dumb LANG=C \
            PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
            /usr/bin/bash --noprofile --norc /root/aura_phase21_chroot_acceptance.sh "$cycle"
    ' sh "$ROOT" "$cycle"
}

teardown() {
    need_root
    if awk -v p="$ROOT" '$2 == p || index($2, p "/") == 1 {found=1} END {exit !found}' /proc/mounts; then
        echo 'TEARDOWN=FAIL_mount_under_chroot_path'
        awk -v p="$ROOT" '$2 == p || index($2, p "/") == 1 {print}' /proc/mounts
        exit 40
    fi
    leftover=$(ps -A -o PID,ARGS 2>/dev/null | awk '$0 ~ /aura_phase21_localhost_server.py/ && $0 !~ /awk/ && $0 !~ /grep/ {print}')
    if [ -n "$leftover" ]; then
        echo 'TEARDOWN=FAIL_localhost_process_remains'
        echo "$leftover"
        exit 41
    fi
    [ "$(getenforce)" = Enforcing ] || { echo 'TEARDOWN=FAIL_SELinux_not_Enforcing'; exit 42; }
    [ "$(getprop sys.boot_completed)" = 1 ] || { echo 'TEARDOWN=FAIL_Android_not_booted'; exit 43; }
    echo 'CHROOT_MOUNTS_REMAINING=none'
    echo 'CHROOT_TEST_PROCESSES_REMAINING=none'
    echo "ANDROID_BOOT_COMPLETED=$(getprop sys.boot_completed)"
    echo "SELINUX=$(getenforce)"
    echo 'ROOTFS_PERSISTED=YES'
    echo 'TEARDOWN=PASS'
}

cleanup_tmp() {
    need_root
    rm -f "$ARCHIVE" "$ACCEPTANCE"
    echo 'TEMPORARY_ARCHIVE_AND_SCRIPT_CLEANUP=PASS'
}

action=${1:-help}
shift || true
case "$action" in
    preflight) preflight ;;
    setup) setup ;;
    install-acceptance) install_acceptance ;;
    rootcheck) rootcheck ;;
    rootcheck-inner) rootcheck_inner "$@" ;;
    network|cycle1|cycle2) run_cycle "$action" ;;
    teardown) teardown ;;
    cleanup-tmp) cleanup_tmp ;;
    *) echo 'usage: phase21_rooted_debian_device.sh preflight|setup|install-acceptance|rootcheck|network|cycle1|cycle2|teardown|cleanup-tmp'; exit 2 ;;
esac
