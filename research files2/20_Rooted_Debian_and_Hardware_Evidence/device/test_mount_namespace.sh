#!/system/bin/sh
set -eu
/system/bin/unshare -m /system/bin/sh -c '
 set -eu
 mount -o rprivate / || mount -o private / || true
 d=/data/local/tmp/aura-mnt-preflight
 mkdir -m 700 "$d"
 mount -o bind /system "$d"
 grep " $d " /proc/mounts
 umount "$d"
 rmdir "$d"
 echo PRIVATE_BIND_AND_CLEANUP=PASS
'
