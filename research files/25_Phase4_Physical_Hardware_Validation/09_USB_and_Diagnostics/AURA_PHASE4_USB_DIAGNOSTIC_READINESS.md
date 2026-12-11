# AURA Phase 4 — USB Diagnostic Readiness

## Evidence

Android ADB was connected over USB during the read-only capture. The kernel exposes UDC names `11201000.usb0`, `11211000.usb1` and `dummy_udc.0`, plus role switches `11201000.usb0-role-switch` and `11211000.usb1-role-switch`. Live `/proc/modules` includes MTU3 and MediaTek USB/Type-C drivers. The Android vendor RC selects `11201000.usb0`, then uses Android properties, configfs, FunctionFS ADB and MTP/ACM functions. This explains the current Android link but is not a native AURA setup procedure.

Android shell could not list `/sys/class/typec` or `/sys/fs/pstore`; `/sys/kernel/config/usb_gadget` is not mounted/visible in the current Android environment. `sys.usb.config` and `sys.usb.state` produced no shell-visible value in the supplemental property query. No UDC, role-switch, PHY, configfs or gadget control was written.

## Native feasibility

The stock kernel/firmware contains substantial USB device-mode support, so a native diagnostic channel is plausible. AURA still needs the exact required module dependency/load order, an appropriate configfs or FunctionFS setup, a small static USB diagnostic protocol, and proof that enabling it does not defeat the battery/power safety policy. An Android ADB daemon or its property actions cannot be assumed available in the native initramfs. No bootloader console, serial port or AURA USB session is demonstrated.

**Result:** G15 PARTIAL. Keep the first intended channel receive-only and bounded; do not expose a shell or writable storage. Validate a mock/module graph before any device mode change.

Evidence: `../../../logs/AURA_Phase4_DeviceInterfaceSupplement_20261210T061430Z.txt`; `../../../logs/AURA_Phase4_VendorInitReadOnly_20261210T061851Z.txt`; `AURA_PHASE4_VENDOR_INIT_SELECTED_EVIDENCE.txt` in the SELinux/vendor-init workstream.
