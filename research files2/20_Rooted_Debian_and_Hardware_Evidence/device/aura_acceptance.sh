#!/usr/bin/bash
set -euo pipefail

cycle=${1:?cycle1, cycle2, or network required}
rootfs_source_hash='27eb7070f3e4e029b534be5b3bdf41eea2f97d1b720910da3d7c59b16f7af55b'

echo "CYCLE=$cycle"
echo "DEBIAN=$(grep '^PRETTY_NAME=' /etc/os-release | cut -d= -f2- | tr -d '"')"
echo "KERNEL=$(uname -r)"
uid=$(/usr/bin/id -u)
echo "CHROOT_ID_U=$uid"
test "$uid" = 0
arch=$(/usr/bin/dpkg --print-architecture)
echo "DEBIAN_ARCH=$arch"
test "$arch" = arm64
echo "DEBIAN_BASH=$(/usr/bin/bash --version | head -n1)"
grep -F "AURA_PHASE19_ROOTFS=configured-minbase" /etc/aura-build
grep -F "$rootfs_source_hash" /etc/aura-chroot-source

case "$cycle" in
network)
    if /usr/bin/getent ahostsv4 deb.debian.org >/var/log/aura/dns-probe.txt 2>&1; then
        echo 'DNS=PASS'
        cat /var/log/aura/dns-probe.txt | head -n 2
    else
        echo 'DNS=BLOCKED'
        cat /var/log/aura/dns-probe.txt | head -n 3
    fi
    aptlog=/var/log/aura/apt-update-probe.log
    if /usr/bin/timeout 12 /usr/bin/apt-get \
        -o Acquire::Retries=0 \
        -o Acquire::http::Timeout=5 \
        -o Acquire::https::Timeout=5 \
        update >"$aptlog" 2>&1; then
        echo 'DEBIAN_HTTPS_APT_UPDATE=PASS'
        DEBIAN_FRONTEND=noninteractive /usr/bin/timeout 90 /usr/bin/apt-get \
            -y --no-install-recommends install python3 sqlite3 \
            >>"$aptlog" 2>&1 || {
                echo 'DEBIAN_PYTHON_SQLITE_INSTALL=BLOCKED'
                tail -n 10 "$aptlog"
                exit 0
            }
        echo 'DEBIAN_PYTHON_SQLITE_INSTALL=PASS'
        /usr/bin/dpkg-query -W -f='${Package} ${Version} ${Status}\n' python3 sqlite3
    else
        echo 'DEBIAN_HTTPS_APT_UPDATE=BLOCKED'
        echo 'DEBIAN_PYTHON_SQLITE_INSTALL=BLOCKED'
        tail -n 10 "$aptlog"
    fi
    ;;
cycle1|cycle2)
    marker=/var/lib/aura/rooted-chroot-persistence.txt
    db=/var/lib/aura/rooted-chroot-acceptance.sqlite3
    if [ "$cycle" = cycle1 ]; then
        printf 'AURA_ROOTED_CHROOT_PERSISTENCE=cycle1\n' >"$marker"
        echo 'PERSISTENCE_WRITE=PASS'
    else
        grep -Fx 'AURA_ROOTED_CHROOT_PERSISTENCE=cycle1' "$marker"
        echo 'PERSISTENCE_REENTRY_READ=PASS'
    fi

    if [ -x /usr/bin/python3 ] && [ -x /usr/bin/sqlite3 ]; then
        PYTHON=/usr/bin/python3
        SQLITE=/usr/bin/sqlite3
        echo 'PYTHON_PROVIDER=DEBIAN_ROOTFS'
        echo 'SQLITE_CLI_PROVIDER=DEBIAN_ROOTFS'
    else
        PYTHON=/data/data/com.termux/files/usr/bin/python3
        SQLITE=/data/data/com.termux/files/usr/bin/sqlite3
        test -x "$PYTHON" && test -x "$SQLITE"
        echo 'PYTHON_PROVIDER=TERMUX_ANDROID_RUNTIME_READONLY_BIND'
        echo 'SQLITE_CLI_PROVIDER=TERMUX_ANDROID_RUNTIME_READONLY_BIND'
    fi
    AURA_CYCLE="$cycle" "$PYTHON" - "$db" <<'PY'
import os, sqlite3, sys
db = sys.argv[1]
cycle = os.environ['AURA_CYCLE']
assert os.getuid() == 0 and os.geteuid() == 0
con = sqlite3.connect(db)
con.execute('CREATE TABLE IF NOT EXISTS cycle_probe (cycle TEXT PRIMARY KEY, uid INTEGER NOT NULL)')
if cycle == 'cycle2':
    old = con.execute("SELECT uid FROM cycle_probe WHERE cycle='cycle1'").fetchone()
    assert old == (0,), old
con.execute('INSERT OR REPLACE INTO cycle_probe(cycle, uid) VALUES (?, ?)', (cycle, os.geteuid()))
con.commit()
rows = con.execute('SELECT cycle, uid FROM cycle_probe ORDER BY cycle').fetchall()
assert (cycle, 0) in rows, rows
print('PYTHON_VERSION=' + sys.version.split()[0])
print('PYTHON_UID=' + str(os.getuid()))
print('SQLITE_MODULE_VERSION=' + sqlite3.sqlite_version)
print('SQLITE_ROWS=' + repr(rows))
con.close()
PY
    echo 'PYTHON_SQLITE_API_TEST=PASS'
    cli_rows=$("$SQLITE" "$db" 'CREATE TABLE IF NOT EXISTS cli_probe (value TEXT PRIMARY KEY); INSERT OR IGNORE INTO cli_probe VALUES ("cli-ok"); SELECT value FROM cli_probe;')
    echo "SQLITE_CLI_RESULT=$cli_rows"
    test "$cli_rows" = cli-ok
    echo "SQLITE_CLI_VERSION=$("$SQLITE" --version | head -n1)"
    echo 'SQLITE_CLI_TEST=PASS'

    port=28751
    [ "$cycle" = cycle1 ] || port=28752
    socket_log="/var/log/aura/socket-activate-$cycle.log"
    /usr/bin/systemd-socket-activate --help >/dev/null 2>&1
    /usr/bin/systemd-socket-activate --listen="127.0.0.1:$port" --accept --inetd \
        /usr/bin/bash --noprofile --norc -c 'printf "AURA_CHROOT_LOCALHOST_OK\\n"' \
        >"$socket_log" 2>&1 &
    server_pid=$!
    server_cleanup() {
        kill "$server_pid" >/dev/null 2>&1 || true
        wait "$server_pid" >/dev/null 2>&1 || true
    }
    trap server_cleanup EXIT
    /usr/bin/sleep 1
    exec 3<>"/dev/tcp/127.0.0.1/$port"
    printf 'AURA_LOOPBACK_PROBE\n' >&3
    IFS= read -r response <&3
    exec 3>&-
    echo "LOCALHOST_RESPONSE=$response"
    test "$response" = AURA_CHROOT_LOCALHOST_OK
    server_cleanup
    trap - EXIT
    echo 'LOCALHOST_SERVICE=PASS'
    ;;
*)
    echo "invalid cycle: $cycle" >&2
    exit 2
    ;;
esac

echo "CYCLE_RESULT=$cycle:PASS"
