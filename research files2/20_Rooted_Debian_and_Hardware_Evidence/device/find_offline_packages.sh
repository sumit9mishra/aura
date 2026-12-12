#!/system/bin/sh
find /data/user/0/com.termux/files /sdcard/Download /data/local/tmp /data/adb -maxdepth 8 -type f \( -name '*.deb' -o -iname 'python3*' -o -iname 'sqlite3*' \) -print 2>/dev/null | head -n 60
