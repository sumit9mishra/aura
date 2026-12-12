#!/usr/bin/env bash
set -Eeuo pipefail

# Derive and validate a Debian 13 ARM64 userspace from the accepted Phase 19
# archive. This is QEMU user-mode testing, not a full-system boot.

INPUT=${1:?usage: phase19_python_sqlite_acceptance.sh INPUT.tar.xz OUTPUT.tar.xz LOG}
OUTPUT=${2:?usage: phase19_python_sqlite_acceptance.sh INPUT.tar.xz OUTPUT.tar.xz LOG}
LOG=${3:?usage: phase19_python_sqlite_acceptance.sh INPUT.tar.xz OUTPUT.tar.xz LOG}
EXPECTED_INPUT_SHA256=27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b

WORK=${WORK:-/work/aura-phase21}
ROOTFS="$WORK/rootfs"
mkdir -p "$(dirname "$OUTPUT")" "$(dirname "$LOG")" "$WORK"
if [[ -e "$OUTPUT" || -e "$ROOTFS" ]]; then
  echo "Refusing to overwrite a prior work tree or output." >&2
  exit 2
fi
exec > >(tee -a "$LOG") 2>&1

cleanup() {
  if [[ -n "${POLICY_BACKUP:-}" && -e "$POLICY_BACKUP" ]]; then
    cp -a "$POLICY_BACKUP" "$ROOTFS/usr/sbin/policy-rc.d"
  elif [[ -n "${POLICY_PATH:-}" ]]; then
    rm -f "$POLICY_PATH"
  fi
}
trap cleanup EXIT

echo "AURA Phase 21: Debian 13 ARM64 Python + SQLite derivation"
date -u '+started_utc=%Y-%m-%dT%H:%M:%SZ'
sha256sum "$INPUT"
actual_input_sha256=$(sha256sum "$INPUT" | awk '{print $1}')
test "$actual_input_sha256" = "$EXPECTED_INPUT_SHA256"
command -v proot >/dev/null
test -x /usr/bin/qemu-aarch64-static

mkdir -p "$ROOTFS"
tar -xJpf "$INPUT" -C "$ROOTFS"
test -x "$ROOTFS/bin/bash"
grep -Fq 'AURA_PHASE19_ROOTFS=configured-minbase' "$ROOTFS/etc/aura-build"

# The accepted archive intentionally omits resolver configuration. Supply the
# VM resolver only during package installation and remove it before export.
mkdir -p "$ROOTFS/etc"
cp /etc/resolv.conf "$ROOTFS/etc/resolv.conf"

POLICY_PATH="$ROOTFS/usr/sbin/policy-rc.d"
POLICY_BACKUP=""
if [[ -e "$POLICY_PATH" ]]; then
  POLICY_BACKUP="$WORK/policy-rc.d.original"
  cp -a "$POLICY_PATH" "$POLICY_BACKUP"
fi
cat > "$POLICY_PATH" <<'POLICY_EOF'
#!/bin/sh
exit 101
POLICY_EOF
chmod 0755 "$POLICY_PATH"

run_arm() {
  proot -0 -q /usr/bin/qemu-aarch64-static -r "$ROOTFS" -w / "$@"
}

echo '[1/5] Refreshing signed Debian Trixie package indexes'
run_arm /usr/bin/env DEBIAN_FRONTEND=noninteractive /usr/bin/apt-get update

echo '[2/5] Installing python3 and sqlite3 from configured Debian repositories'
run_arm /usr/bin/env DEBIAN_FRONTEND=noninteractive /usr/bin/apt-get install -y --no-install-recommends python3 sqlite3
run_arm /usr/bin/dpkg --audit
architecture=$(run_arm /usr/bin/dpkg --print-architecture)
printf 'dpkg_architecture=%s\n' "$architecture"
test "$architecture" = arm64
cleanup
POLICY_PATH=""
POLICY_BACKUP=""

echo '[3/5] Python and Python SQLite acceptance'
cat > "$ROOTFS/tmp/aura-phase21-python-test.py" <<'PY_EOF'
import os
import sqlite3
import sys

db_path = "/tmp/aura-phase21-python.sqlite"
try:
    os.unlink(db_path)
except FileNotFoundError:
    pass
with sqlite3.connect(db_path) as db:
    db.execute("create table check_data (id integer primary key, value text not null)")
    db.execute("insert into check_data(value) values (?)", ("python-arm64-ok",))
    assert db.execute("select value from check_data where id=1").fetchone() == ("python-arm64-ok",)
print("python_version=" + sys.version.split()[0])
print("python_sqlite_version=" + sqlite3.sqlite_version)
print("PYTHON_SQLITE_ROUNDTRIP=PASS")
PY_EOF
run_arm /usr/bin/python3 /tmp/aura-phase21-python-test.py

echo '[4/5] sqlite3 CLI read/write against Python-created database'
cli_result=$(run_arm /usr/bin/sqlite3 /tmp/aura-phase21-python.sqlite "insert into check_data(value) values ('sqlite-cli-ok'); select group_concat(value, ',') from (select value from check_data order by id);")
printf 'sqlite_cli_values=%s\n' "$cli_result"
test "$cli_result" = 'python-arm64-ok,sqlite-cli-ok'
echo 'SQLITE3_CLI_ROUNDTRIP=PASS'

echo '[5/5] Package-state and archive checks'
run_arm /usr/bin/dpkg-query -W -f='${binary:Package}=${Version}\n' python3 sqlite3 libsqlite3-0
audit=$(run_arm /usr/bin/dpkg --audit)
test -z "$audit"
grep -q '^AURA_PHASE19_ROOTFS=configured-minbase$' "$ROOTFS/etc/aura-build"
printf 'AURA_PHASE21_PACKAGES=python3,sqlite3\n' >> "$ROOTFS/etc/aura-build"
rm -f "$ROOTFS/etc/resolv.conf" "$ROOTFS/tmp/aura-phase21-python-test.py"
run_arm /usr/bin/apt-get clean
rm -rf "$ROOTFS/var/lib/apt/lists"/*

# Normalize archive ordering, ownership and mtimes so the derivative has a
# stable, reviewable representation. Existing file contents and modes remain.
tar --sort=name --mtime='@0' --owner=0 --group=0 --numeric-owner \
  --format=pax --pax-option=delete=atime,delete=ctime \
  -C "$ROOTFS" -cf - . | xz -T2 -6 > "$OUTPUT"

sha256sum "$OUTPUT"
stat -c 'output_archive_bytes=%s' "$OUTPUT"
xz -t "$OUTPUT"
echo 'RESULT=PASS'
date -u '+finished_utc=%Y-%m-%dT%H:%M:%SZ'
