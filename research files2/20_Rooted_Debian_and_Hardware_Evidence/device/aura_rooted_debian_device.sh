#!/system/bin/sh
set -eu

ROOT=/data/adb/aura-debian-chroot-phase20
STAGE=/data/adb/.aura-debian-chroot-phase20.stage
ARCHIVE=/data/local/tmp/aura-debian13-phase19.tar.xz
EXPECTED_SHA=27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b
XZ=/data/user/0/com.termux/files/usr/bin/xz
PY=/data/user/0/com.termux/files/usr/bin/python3
MOUNT_HELPER=/data/local/tmp/aura_mount_helper.py
NS_RUNNER=/data/local/tmp/aura_namespace_runner.sh

need_root() {
    [ "$(id -u)" = 0 ] || { echo 'BLOCKED=Magisk_UID0_required'; exit 10; }
    [ "$(getenforce)" = Enforcing ] || { echo 'BLOCKED=SELinux_must_remain_Enforcing'; exit 11; }
}

run_chroot() {
    mode=$1
    shift
    /system/bin/unshare -m /system/bin/sh "$NS_RUNNER" "$ROOT" "$mode" "$@"
}

preflight() {
    need_root
    echo 'PREFLIGHT=PASS'
    echo "MODEL=$(getprop ro.product.model)"
    echo "DEVICE=$(getprop ro.product.device)"
    echo "BUILD=$(getprop ro.build.display.id)"
    echo "ANDROID=$(getprop ro.build.version.release)"
    echo "SLOT=$(getprop ro.boot.slot_suffix)"
    echo "KERNEL=$(uname -r)"
    echo "ROOT_ID=$(id)"
    echo "ROOT_CONTEXT=$(cat /proc/self/attr/current 2>/dev/null || echo unavailable)"
    echo "UID_MAP=$(cat /proc/self/uid_map | tr '\n' ';')"
    echo "SELINUX=$(getenforce)"
    echo "DATA=$(df -h /data | tail -n 1)"
    echo 'PROOT_PROCESSES_BEGIN'
    ps -A -o PID,ARGS 2>/dev/null | grep -E '[p]root|[p]root-distro' || echo none
    echo 'PROOT_PROCESSES_END'
    echo 'IP_ROUTES_BEGIN'
    ip route 2>&1 || true
    echo 'IP_ROUTES_END'
    echo 'THERMAL_SERVICE_BEGIN'
    dumpsys thermalservice 2>/dev/null | grep -i -E 'Thermal Status|Current temperatures|Temperature\{' | head -n 12 || true
    echo 'THERMAL_SERVICE_END'
    echo "ROOTFS_TARGET_EXISTS=$([ -e "$ROOT" ] && echo yes || echo no)"
}

setup() {
    need_root
    if [ -d "$ROOT" ]; then
        [ -f "$ROOT/etc/aura-chroot-source" ] || { echo 'BLOCKED=existing_rootfs_not_AURA_managed'; exit 12; }
        grep -F "$EXPECTED_SHA" "$ROOT/etc/aura-chroot-source"
        echo 'SETUP=PASS_EXISTING_VERIFIED_ROOTFS_REUSED'
        exit 0
    fi
    [ ! -e "$STAGE" ] || { echo 'BLOCKED=staging_path_exists_preserved'; exit 13; }
    [ -f "$ARCHIVE" ] || { echo 'BLOCKED=verified_archive_missing'; exit 14; }
    [ -x "$XZ" ] && [ -x "$PY" ] || { echo 'BLOCKED=Termux_xz_or_Python_missing'; exit 15; }
    actual=$(sha256sum "$ARCHIVE" | awk '{print $1}')
    echo "DEVICE_ARCHIVE_SHA256=$actual"
    [ "$actual" = "$EXPECTED_SHA" ] || { echo 'BLOCKED=archive_hash_mismatch'; exit 16; }
    "$XZ" -t "$ARCHIVE"
    mkdir -m 0755 "$STAGE"
    if ! "$XZ" -dc "$ARCHIVE" | /system/bin/tar -xf - -C "$STAGE"; then
        echo 'BLOCKED=archive_extraction_failed_stage_preserved'
        exit 17
    fi
    [ -r "$STAGE/etc/os-release" ] && [ -x "$STAGE/usr/bin/bash" ]
    [ "$(/system/bin/chroot "$STAGE" /usr/bin/dpkg --print-architecture)" = arm64 ]
    grep -F 'AURA_PHASE19_ROOTFS=configured-minbase' "$STAGE/etc/aura-build"
    printf 'source_sha256=%s\nsource=Phase19 verified Debian 13.8 trixie arm64 configured-minbase\n' \
        "$EXPECTED_SHA" >"$STAGE/etc/aura-chroot-source"
    mkdir -p "$STAGE/system" "$STAGE/apex/com.android.runtime" \
        "$STAGE/apex/com.android.i18n" "$STAGE/data/data/com.termux/files/usr"
    chmod 0700 "$STAGE/root"
    mv "$STAGE" "$ROOT"
    echo "ROOTFS=$ROOT"
    echo "ROOTFS_SIZE=$(du -sh "$ROOT" | awk '{print $1}')"
    echo 'SETUP=PASS_DEBIAN13_ARM64_CHROOT_CREATED'
}

install_tests() {
    need_root
    [ -d "$ROOT" ] || { echo 'BLOCKED=rootfs_not_setup'; exit 18; }
    [ -f /data/local/tmp/aura_acceptance.sh ] || { echo 'BLOCKED=acceptance_script_not_pushed'; exit 19; }
    cp /data/local/tmp/aura_acceptance.sh "$ROOT/root/aura_acceptance.sh"
    chmod 0700 "$ROOT/root/aura_acceptance.sh"
    echo 'ACCEPTANCE_SCRIPT_INSTALLED_IN_CHROOT_COPY=PASS'
}

entry() {
    need_root
    run_chroot none -c 'printf "ENTRY_UID="; /usr/bin/id -u; printf "DEBIAN_ARCH="; /usr/bin/dpkg --print-architecture; /usr/bin/bash --version | head -n 1'
    echo 'ENTRY=PASS'
}

rootcheck() {
    need_root
    run_chroot none rootcheck
}

network() {
    need_root
    run_chroot none -c '/root/aura_acceptance.sh network'
}

cycle() {
    need_root
    name=$1
    run_chroot runtime -c "/root/aura_acceptance.sh $name"
}

teardown() {
    need_root
    if grep -F "$ROOT/" /proc/mounts >/dev/null 2>&1; then
        echo 'TEARDOWN=FAIL_host_mount_remains'
        grep -F "$ROOT/" /proc/mounts
        exit 20
    fi
    if ps -A -o ARGS 2>/dev/null | grep -E '[s]ystemd-socket-activate|[a]ura_acceptance\.sh'; then
        echo 'TEARDOWN=FAIL_test_process_remains'
        exit 21
    fi
    [ "$(getenforce)" = Enforcing ] || { echo 'TEARDOWN=FAIL_SELinux_not_Enforcing'; exit 22; }
    echo 'HOST_MOUNTS_REMAINING=none'
    echo 'CHROOT_TEST_PROCESSES_REMAINING=none'
    echo "SELINUX=$(getenforce)"
    echo "THERMAL_STATUS=$(dumpsys thermalservice 2>/dev/null | grep -i 'Thermal Status' | head -n 1)"
    echo 'ROOTFS_PERSISTED=YES (retained for file/database persistence and next session)'
    echo 'TEARDOWN=PASS'
}

action=${1:-help}
shift || true
case "$action" in
    preflight) preflight ;;
    setup) setup ;;
    install-tests) install_tests ;;
    entry) entry ;;
    rootcheck) rootcheck ;;
    network) network ;;
    cycle1|cycle2) cycle "$action" ;;
    teardown) teardown ;;
    *) echo 'usage: aura_rooted_debian_device.sh preflight|setup|install-tests|entry|rootcheck|network|cycle1|cycle2|teardown'; exit 2 ;;
esac
