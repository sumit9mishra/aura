#!/system/bin/sh
set -e
P=/data/user/0/com.termux/files/usr
"$P/bin/python3" - <<'PY'
import sys,sqlite3,ssl
print('TERMUX_PYTHON='+sys.version.split()[0])
print('TERMUX_PREFIX='+sys.prefix)
print('SQLITE_MODULE='+sqlite3.sqlite_version)
print('SSL_OPENSSL='+ssl.OPENSSL_VERSION)
PY
"$P/bin/sqlite3" --version | head -n1
ls -ldZ /system /apex "$P" "$P/bin/python3" "$P/bin/sqlite3" "$P/lib/python3.14/lib-dynload/_sqlite3*.so" 2>&1 | head -n 12
