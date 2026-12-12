#!/data/user/0/com.termux/files/usr/bin/python3
"""Small libc mount helper; called only inside an unshared mount namespace."""
import ctypes
import os
import sys

libc = ctypes.CDLL(None, use_errno=True)
libc.mount.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p,
                       ctypes.c_ulong, ctypes.c_void_p]
libc.umount2.argtypes = [ctypes.c_char_p, ctypes.c_int]

MS_RDONLY = 1
MS_BIND = 4096
MS_REMOUNT = 32
MS_REC = 16384
MS_PRIVATE = 1 << 18


def check(result, operation):
    if result != 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), operation)


def mount_call(source, target, flags):
    src = source.encode() if source else None
    dst = target.encode()
    check(libc.mount(src, dst, None, flags, None), f"mount {source} {target}")


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: aura_mount_helper.py private|bind-ro|umount|check-ro [source] [target]")
    action = sys.argv[1]
    if action == "private":
        mount_call(None, "/", MS_REC | MS_PRIVATE)
        print("MOUNT_PROPAGATION=REC_PRIVATE")
    elif action == "bind-ro" and len(sys.argv) == 4:
        source, target = sys.argv[2:]
        mount_call(source, target, MS_BIND)
        try:
            mount_call(source, target, MS_REMOUNT | MS_BIND | MS_RDONLY)
        except Exception:
            libc.umount2(target.encode(), 0)
            raise
        print(f"BIND_RO=PASS {source} -> {target}")
    elif action == "umount" and len(sys.argv) == 3:
        target = sys.argv[2]
        check(libc.umount2(target.encode(), 0), f"umount {target}")
        print(f"UMOUNT=PASS {target}")
    elif action == "check-ro" and len(sys.argv) == 3:
        target = sys.argv[2]
        for line in open("/proc/self/mounts", encoding="utf-8"):
            fields = line.split()
            if len(fields) >= 4 and fields[1] == target:
                if "ro" not in fields[3].split(","):
                    raise SystemExit(f"BIND_RO=FAIL {target} options={fields[3]}")
                print(f"BIND_RO=VERIFIED {target} options={fields[3]}")
                return
        raise SystemExit(f"BIND_RO=FAIL mount-not-found {target}")
    else:
        raise SystemExit("invalid mount helper arguments")


if __name__ == "__main__":
    main()
