# AURA Phase 4 — SELinux and Vendor Init Resolution

## Live evidence

The current Android kernel reports SELinux `Enforcing`. `/vendor/etc/selinux` contains vendor CIL policy, property/service/hardware-service contexts and file contexts. This confirms that OOS14 boots with an Android policy stack; it does not make that policy directly usable with an AURA root filesystem, different services, labels or process domains. AURA must not force permissive mode as a shortcut.

Read-only ADB read the live `.640` RCs. `init.mt6895.rc` imports connectivity, MT6895 USB, project, modem, dynamic sensor and other Android-specific RCs. It sets `vendor.all.modules.ready`, invokes `mount_all --early` and `mount_all --late`, and executes `tune2fs` against `/dev/block/by-name/userdata`. It also contains many Android property actions and writes to CPU, power, cpuset and vendor sysfs nodes. The project RC imports `init.mtkgki.rc`. The Type-C/USB RC selects controller `11201000.usb0`, uses Android properties and configfs functions, and writes controller/gadget state. Connectivity RC starts Android `conninfra_loader`/dump services; the sensor RC assigns Android ownership and permissions to sensor nodes.

These concrete side effects mean vendor RC files cannot be copied or imported wholesale. Reuse must be limited to reviewed dependency facts and any strictly necessary, individually validated read-only or module-loading steps. Never carry over userdata `mount_all`/`tune2fs` actions.

## Result and next engineering step

**G12 BLOCKED; G13 BLOCKED.** AURA's initramfs has no complete policy/label integration, Android property service, binder/HAL service graph or verified early-init transition. The native candidate's `/init` and SELinux outcome with stock vendor_boot have not been physically observed. Keep SELinux protection enabled; create a minimal explicit AURA policy/init contract offline and test policy compilation and denial behavior against the target kernel. Keep Android userdata unmounted.

Evidence: `../../../logs/AURA_Phase4_VendorInitReadOnly_20261210T061851Z.txt` (SHA-256 `1359e06812cd5085b2ed5a2721a0b8f606b37f7e4e2ca06d3631622d6b817114`); compact selected lines `AURA_PHASE4_VENDOR_INIT_SELECTED_EVIDENCE.txt` (SHA-256 `a0aaa05795be75bf5d581e535a28bff3fc7267c17eaf8800f21e015fbbd6b8d6`); previous exact dependency map `../../05_SELinux_and_Vendor_Init/AURA_CPH2411_OOS14_640_INIT_SELINUX_DEPENDENCY_MAP.md`.
