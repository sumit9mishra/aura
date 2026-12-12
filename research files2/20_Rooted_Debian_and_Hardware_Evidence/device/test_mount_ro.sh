#!/system/bin/sh
set -eu
/system/bin/unshare -m /system/bin/sh -c '
 set -eu
 /data/user/0/com.termux/files/usr/bin/python3 -c '\''import ctypes,sys; l=ctypes.CDLL(None,use_errno=True); l.mount.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_ulong,ctypes.c_void_p]; r=l.mount(None,b"/",None,0x4000|0x40000,None); e=ctypes.get_errno(); print("PRIVATE",r,e); sys.exit(0 if r==0 else 1)'\''
 d=/data/local/tmp/aura-mnt-rotest
 mkdir -m 700 "$d"
 mount -o bind /data/user/0/com.termux/files/usr "$d"
 /data/user/0/com.termux/files/usr/bin/python3 -c '\''import ctypes,sys; l=ctypes.CDLL(None,use_errno=True); l.mount.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_ulong,ctypes.c_void_p]; r=l.mount(b"/data/user/0/com.termux/files/usr",b"/data/local/tmp/aura-mnt-rotest",None,0x20|0x1000|1,None); e=ctypes.get_errno(); print("REMOUNT_RO",r,e); sys.exit(0 if r==0 else 1)'\''
 grep " $d " /proc/mounts
 umount "$d"
 rmdir "$d"
 echo READONLY_BIND_TEST=PASS
'