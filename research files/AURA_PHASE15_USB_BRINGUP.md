# AURA Phase 15 — CPH2411 USB Diagnostic Bring-up

**Date:** 9 December 2026  
**Target:** OOS14.0.0.640(EX01), CPH2411 / OP5566L1 / MT6895.  
**Scope:** Exact stock firmware/module analysis and off-device code/tests only. No module insertion, gadget binding, ADB/Fastboot, or hardware-control write was performed.

## Result

**PARTIAL — exact module hashes, order, dependency metadata and CRC compatibility are closed; board probe, Type-C role selection and physical UDC enumeration remain untested.** The seven-module candidate set's 495 imported CRCs all match the exact stock kernel/provider CRCs. AURA v0.3 contains a read-only planner/probe and explicitly gated module preflight/activation path, but no automatic driver loading, ConfigFS writes, gadget binding or privileged USB shell.

## Exact stock configuration and device-tree wiring

Embedded `.640` `IKCONFIG` confirms `CONFIG_USB_PHY=y`, `CONFIG_USB_GADGET=y`, `CONFIG_USB_CONFIGFS=y`, `CONFIG_USB_CONFIGFS_ACM=y`, `CONFIG_TYPEC=y`, `CONFIG_USB_ROLE_SWITCH=y`, `CONFIG_EXTCON=y`, `CONFIG_USB_MTU3=m`, `CONFIG_MODULES=y`, `CONFIG_MODVERSIONS=y` and `CONFIG_SECURITY_SELINUX=y`.

The exact base FDT in vendor_boot describes `/soc/usb0@11201000` as MTU3 OTG with role-switch, vusb33, clock and PHY references. The referenced XSPHY node and `/extcon_usb`/`type_c_port0` and MT6375 TCPC nodes form a plausible provider graph. This is parsed device-tree evidence, not proof of LK-selected overlay, successful probe, USB device role, or enumeration. See the Phase 14 provider evidence and Phase 15 overlay report.

## Exact platform-ramdisk modules

The module names below are from the `.640` vendor_boot platform ramdisk `/lib/modules`. `modules.load` gives 1-based positions; `modules.dep` gives the listed module-to-module dependency edges. All seven exact module imports were CRC-validated in [the ABI report](AURA_PHASE15_KERNEL_ABI_VALIDATION.md).

| Module | `modules.load` line | `modules.dep` dependency | SHA-256 |
|---|---:|---|---|
| `phy-mtk-xsphy.ko` | 94 | none listed | `23cacfcdbef41264de77b8f1cb091ffb68747cac6ed4bd405d47b54b1f94da39` |
| `mtu3.ko` | 96 | none listed | `9160653f67b44ae8d785cb8ae9afa14a884892d7cc9bc47558073a97e6b69f5a` |
| `mux_switch.ko` | 98 | none listed | `130a6004a140090799e482b062f7f7b3ee84f8a0da625f0f438a561edc14375d` |
| `pd_dbg_info.ko` | 159 | none listed | `5d7462b91f520ef4c5b0048ef626dcb7910969d85cee2dcd4e04f25bb056cdb3` |
| `tcpc_class.ko` | 160 | `pd_dbg_info.ko` | `9157177853ad829c7abc30ce2663e013279b5548b9c4c2ede43d3f781b1c62c7` |
| `tcpc_mt6375.ko` | 161 | `tcpc_class.ko`, `pd_dbg_info.ko` | `4ca0b4c400cf1d259ffadd5c0f78450bf57bb3cb485e70f1cc180c9ca9201f24` |
| `extcon-mtk-usb.ko` | 173 | `tcpc_class.ko`, `pd_dbg_info.ko` | `b0a8249ba0cf4b7aee8f7249fed007cbea0b749c2896c1befbe707a91e17026f` |

The tested load order preserves stock order and dependency order: PHY, MTU3, mux, PD debug provider, TCPC class, MT6375 TCPC, MTK extcon. This is a candidate order only. `modules.dep` records no module dependency for PHY, MTU3 or mux; that does not prove their DT clock/regulator/reset providers are built in or already initialized.

### Minimum set assessment

- **Controller path:** `phy-mtk-xsphy` then `mtu3` is the smallest plausible controller/PHY candidate from exact modules and DT compatibles.
- **Role path:** `pd_dbg_info`, `tcpc_class`, `tcpc_mt6375`, and `extcon-mtk-usb` make up the observed Type-C dependency chain and are likely needed to establish host/device role for the port.
- **Mux path:** `mux_switch` occurs in stock `modules.load`; its necessity for basic UDC presence is not proven.
- **ACM function:** ConfigFS and ACM are built in. This proves compiled support only; it does not create/bind a gadget. The helper never writes ConfigFS.
- **Firmware:** the exact module metadata captured no per-module firmware request for these seven candidates. That does not rule out firmware, bootloader setup or Android policy elsewhere in the broader device path.

## AURA v0.3 implementation

`phase15-delivery/usb-bringup.sh` provides:

- `--plan`: prints the dependency-aware candidate sequence and does not load modules.
- `--probe` (default): discovers `/sys/class/udc` and `ttyGS*`, checks existing device nodes, and reports explicit missing/unknown statuses. It performs no writes.
- `--preflight`: checks all seven module files against pinned SHA-256 values and checks the supplied ABI summary reports MATCH. It performs no writes.
- `--activate`: requires an explicit confirmation token, root, the exact stock kernel release, preflight success and a bounded `insmod` timeout (8 seconds per module). It loads only the seven listed modules. UDC appearance is bounded to 10 seconds. Dynamic `ttyGS*` nodes, when needed, are created mode `0600` only after activation, validated numeric major/minor values and a discovered UDC. It never binds a gadget or starts a shell. On failure, it removes only a node it created; loaded modules are not automatically unloaded.

The helper is not invoked automatically by PID 1. v0.3 emits truthful startup markers for mounted proc/sys, unknown SELinux state, skipped module setup, unknown/unbound USB, unknown thermal status and the local-console diagnostic stage. `AURA_DIAGNOSTIC_READY` is emitted only after the local console is tested open. `AURA_MODULES_READY`, `AURA_USB_GADGET_READY`, and `AURA_SECURITY_READY` are deliberately absent unless those conditions are actually verified.

Mock tests passed for read-only plan/probe, no writes on probe, missing UDC, activation guard, exact seven-module hash/ABI preflight, missing module, CRC mismatch, unverified provider and shell syntax. The QEMU regression suite passed with the plan/probe commands. These are host-side logic checks; no module was loaded and no actual OnePlus UDC was observed.

## Evidence files

- [Module dependency graph](phase15-delivery/usb-dependency-graph.json)
- [Candidate load order](phase15-delivery/usb-module-load-order.txt)
- [Firmware request inventory](phase15-delivery/usb-firmware-manifest.csv)
- [USB helper](phase15-delivery/usb-bringup.sh)
- [USB helper tests](phase15-delivery/tests/test_usb_bringup.py)
- [Per-module ABI table](phase15-delivery/usb-module-abi-validation.csv)
- [Raw Phase 15 acceptance log](logs/AURA_Phase15_v03_OfflineAcceptance_20261209.txt)
- [Exact `.640` CRC analysis](AURA_PHASE15_KERNEL_ABI_VALIDATION.md)

## Remaining hardware blockers

The stock DTBO selection, OnePlus LK fixups, final role-switch state, clocks/resets/regulators, PHY and TCPC probe sequence, module init side effects, `CONFIGFS` mount policy, SELinux permissions and cable enumeration are not established off-device. Do not load this set in generic QEMU or WSL: its MT6895 platform modules are not compatible with those kernels.
