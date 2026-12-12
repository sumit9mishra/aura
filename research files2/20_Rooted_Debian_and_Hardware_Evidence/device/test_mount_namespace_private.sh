#!/system/bin/sh
set -eu
/system/bin/unshare -m /system/bin/sh -c '
 set -eu
 /data/user/0/com.termux/files/usr/bin/python3 -c '\''import ctypes,sys; libc=ctypes.CDLL(None,use_errno=True); libc.mount.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_ulong,ctypes.c_void_p]; r=libc.mount(None,b"/",None,0x4000|0x40000,None); e=ctypes.get_errno(); print("MOUNT_PRIVATE_RESULT",r,"ERRNO",e); sys.exit(0 if r==0 else 1)'\''
 awk '\''$5=="/" {print "ROOT_MOUNTINFO="$0; exit}'\'' /proc/self/mountinfo
 d=/data/local/tmp/aura-mnt-preflight
 mkdir -m 700 "$d"
 mount -o bind /system "$d"
 grep " $d " /proc/mounts
 umount "$d"
 rmdir "$d"
 echo PRIVATE_BIND_AND_CLEANUP=PASS
'
