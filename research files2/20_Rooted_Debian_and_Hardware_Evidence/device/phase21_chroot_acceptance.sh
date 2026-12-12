#!/usr/bin/bash
set -euo pipefail

cycle=${1:?cycle1, cycle2, or network required}
rootfs_hash='a7c3c1c73a4067e5b406d22e0456ab0826e20828e370087bd76a68bbd1a0258e'

echo "CYCLE=$cycle"
echo "DEBIAN=$(grep '^PRETTY_NAME=' /etc/os-release | cut -d= -f2- | tr -d '"')"
echo "CHROOT_UID=$(/usr/bin/id -u)"
test "$(/usr/bin/id -u)" = 0
echo "DEBIAN_ARCH=$(/usr/bin/dpkg --print-architecture)"
test "$(/usr/bin/dpkg --print-architecture)" = arm64
echo "KERNEL=$(uname -r)"
grep -F 'AURA_PHASE21_PACKAGES=python3,sqlite3' /etc/aura-build
grep -F "archive_sha256=$rootfs_hash" /etc/aura-chroot-source

case "$cycle" in
network)
    /usr/bin/python3 - <<'PY'
import socket
try:
    answer = socket.getaddrinfo('deb.debian.org', 443, type=socket.SOCK_STREAM)
    print('DNS=PASS ' + str(answer[0][4]))
except Exception as exc:
    print('DNS=BLOCKED ' + repr(exc))
try:
    from urllib.request import urlopen
    with urlopen('https://deb.debian.org/', timeout=6) as response:
        print('HTTPS=PASS status=' + str(response.status))
except Exception as exc:
    print('HTTPS=BLOCKED ' + repr(exc))
PY
    ;;
cycle1|cycle2)
    marker=/var/lib/aura/phase21-persistence.txt
    db=/var/lib/aura/phase21-acceptance.sqlite3
    if [ "$cycle" = cycle1 ]; then
        printf 'AURA_PHASE21_PERSISTENCE=cycle1\n' >"$marker"
        echo 'PERSISTENCE_WRITE=PASS'
    else
        grep -Fx 'AURA_PHASE21_PERSISTENCE=cycle1' "$marker"
        echo 'PERSISTENCE_REENTRY_READ=PASS'
    fi

    AURA_CYCLE="$cycle" /usr/bin/python3 - "$db" <<'PY'
import os, sqlite3, sys
db, cycle = sys.argv[1], os.environ['AURA_CYCLE']
assert os.getuid() == os.geteuid() == 0
con = sqlite3.connect(db)
con.execute('CREATE TABLE IF NOT EXISTS cycle_probe (cycle TEXT PRIMARY KEY, uid INTEGER NOT NULL)')
if cycle == 'cycle2':
    row = con.execute("SELECT uid FROM cycle_probe WHERE cycle='cycle1'").fetchone()
    assert row == (0,), row
con.execute('INSERT OR REPLACE INTO cycle_probe(cycle, uid) VALUES (?, ?)', (cycle, os.geteuid()))
con.commit()
print('PYTHON_VERSION=' + sys.version.split()[0])
print('PYTHON_UID=' + str(os.getuid()))
print('SQLITE_MODULE_VERSION=' + sqlite3.sqlite_version)
print('SQLITE_ROWS=' + repr(con.execute('SELECT cycle, uid FROM cycle_probe ORDER BY cycle').fetchall()))
con.close()
PY
    echo 'PYTHON_SQLITE_API_TEST=PASS'
    cli_result=$(/usr/bin/sqlite3 "$db" 'CREATE TABLE IF NOT EXISTS cli_probe (value TEXT PRIMARY KEY); INSERT OR IGNORE INTO cli_probe VALUES ("sqlite-cli-ok"); SELECT value FROM cli_probe;')
    echo "SQLITE_CLI_RESULT=$cli_result"
    test "$cli_result" = sqlite-cli-ok
    echo "SQLITE_CLI_VERSION=$(/usr/bin/sqlite3 --version | head -n1)"
    echo 'SQLITE_CLI_TEST=PASS'

    port=28761
    [ "$cycle" = cycle2 ] && port=28762
    server=/tmp/aura_phase21_localhost_server.py
    server_input=/tmp/aura_phase21_localhost_server.stdin
    server_log=/tmp/aura_phase21_localhost_server.log
    cat >"$server" <<'PY'
import socket, sys
port = int(sys.argv[1])
with socket.socket() as srv:
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(('127.0.0.1', port))
    srv.listen(1)
    conn, _ = srv.accept()
    with conn:
        request = conn.recv(100)
        conn.sendall(b'AURA_PHASE21_LOOPBACK_OK:' + request)
PY
    : >"$server_input"
    : >"$server_log"
    /usr/bin/python3 "$server" "$port" <"$server_input" >"$server_log" 2>&1 &
    server_pid=$!
    cleanup_server() {
        kill "$server_pid" 2>"$server_log" || true
        wait "$server_pid" 2>>"$server_log" || true
        rm -f "$server" "$server_input" "$server_log"
    }
    trap cleanup_server EXIT
    /usr/bin/sleep 1
    AURA_PORT="$port" /usr/bin/python3 - <<'PY'
import os, socket
port = int(os.environ['AURA_PORT'])
with socket.create_connection(('127.0.0.1', port), timeout=4) as client:
    client.sendall(b'ping')
    response = client.recv(100).decode()
assert response == 'AURA_PHASE21_LOOPBACK_OK:ping', response
print('LOCALHOST_RESPONSE=' + response)
PY
    wait "$server_pid"
    if [ -s "$server_log" ]; then
        cat "$server_log"
    fi
    trap - EXIT
    rm -f "$server" "$server_input" "$server_log"
    echo 'LOCALHOST_SERVICE=PASS'
    ;;
*)
    echo "invalid cycle: $cycle" >&2
    exit 2
    ;;
esac

echo "CYCLE_RESULT=$cycle:PASS"
