# AURA Phase 15 — Exact `.640` Kernel Symbol and Module ABI Validation

**Date:** 9 December 2026  
**Target:** OnePlus 10R CPH2411 / MT6895 / OOS14.0.0.640(EX01)  
**Scope:** Offline analysis of the OTA-verified stock kernel and exact vendor platform modules. No phone, ADB, Fastboot, module insertion, or partition operation occurred.

## Result

**PASS — stock exported CRCs and the complete selected USB/Type-C module import set were recovered and compared.** The reconstructed table contains 14,402 exported symbols (6,071 regular and 8,331 GPL entries). All **495 imported symbol CRCs** across the seven exact platform-ramdisk modules match either the `.640` built-in kernel export table or the CRC exported by the exact stock provider module. Result: 495 MATCH, 0 MISMATCH, 0 SYMBOL NOT FOUND, 0 CRC NOT RECOVERABLE, and 0 PROVIDER NOT VERIFIED.

This establishes module ABI CRC compatibility only. It does not establish successful driver probe, device-tree correctness, role negotiation, gadget binding, or safe physical USB operation.

## Inputs and integrity

The input was the kernel component extracted from the manifest-verified `.640` `boot.img`, not the `.500` source checkout. The compressed Android boot kernel component hash is `ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f`. After gzip decompression, the ARM64 Linux `Image` hash is `cf452242142fad72ddc31ed2d4117bd0b4916d44412ab245725f1c1d930779c4` (49,040,972 bytes). The originating `.640` boot image hash remains `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea`.

The vendor modules were extracted from the exact `.640` vendor_boot platform ramdisk. Their per-file hashes and vermagic are included in `vendor-module-imported-crcs.csv`; module artifact SHA-256 values also agree with Phase 13's stock module manifest.

## Reconstruction method

1. The stock ARM64 `Image` was passed to `vmlinux-to-elf` **1.4.0** in an isolated Python virtual environment. PyPI's published wheel hash is `e39db53723ae97f8fa45cae3626224212b382fef1318564b20ac3a7355530097`; PyPI provenance identifies the publisher repository `marin-m/vmlinux-to-elf` and publishing commit `f6cf091ef7842594132a7f2d30e65bf494c2533b`. The installed wheel hash was checked against that value. Tool description and provenance: [PyPI release 1.4.0](https://pypi.org/project/vmlinux-to-elf/1.4.0/) and [upstream repository](https://github.com/marin-m/vmlinux-to-elf).
2. The tool recovered the embedded kallsyms table (170,351 entries), including `__ksymtab_*` markers, and emitted a reconstructed ELF. It warned that the kernel address base is heuristic. The parser therefore checks image bounds, table cardinality, relative name pointers and the recovered values against module imports; generated addresses are labeled as reconstructed rather than original ELF section addresses.
3. The embedded `IKCONFIG` was found between `IKCFG_ST` and `IKCFG_ED`, decompressed, and hashed. It confirms `CONFIG_KALLSYMS=y`, `CONFIG_KALLSYMS_ALL=y`, `CONFIG_MODVERSIONS=y`, `CONFIG_LTO=y`, `CONFIG_SECURITY_SELINUX=y`, `CONFIG_USB_GADGET=y`, `CONFIG_USB_CONFIGFS=y`, `CONFIG_USB_CONFIGFS_ACM=y`, and `CONFIG_USB_MTU3=m`. `CONFIG_MODULE_REL_CRCS` is unset in the embedded config, so this build's `__kcrctab` entries are treated as direct 32-bit CRC values.
4. ARM64 `__ksymtab` records are 12-byte PREL32 entries. Their relative name offsets resolve to 6,071 regular and 8,331 GPL symbols. The corresponding raw CRC regions contain exactly 6,071 and 8,331 32-bit words. The two raw ranges and hashes are preserved under `phase15-delivery/kernel-analysis/`.
5. `modprobe --dump-modversions` from the installed kmod parser decoded each exact module's `__versions` section. For provider modules, `readelf -sW` exposed absolute `__crc_<symbol>` values in the stock module ELF symbol tables. Imported CRCs were compared to the kernel table first and then exact provider-module CRCs. All 495 matched, providing an independent cross-check of the extraction and table ordering.

The main repeatable tools are [recover_kernel_metadata.py](phase15-delivery/scripts/recover_kernel_metadata.py) and [validate_kernel_crcs.py](phase15-delivery/scripts/validate_kernel_crcs.py). Complete tables: [stock-kernel-exported-symbols.csv](phase15-delivery/stock-kernel-exported-symbols.csv), [stock-kernel-exported-crcs.csv](phase15-delivery/stock-kernel-exported-crcs.csv), [vendor-module-imported-crcs.csv](phase15-delivery/vendor-module-imported-crcs.csv), and [usb-module-abi-validation.csv](phase15-delivery/usb-module-abi-validation.csv). The reconstructed ELF, kallsyms list, config and raw CRC table slices are under [kernel-analysis](phase15-delivery/kernel-analysis/).

## USB/Type-C module verdicts

| Exact `.640` module | Imported symbols | CRC matches | ABI status |
|---|---:|---:|---|
| `phy-mtk-xsphy.ko` | 57 | 57 | MATCH |
| `mtu3.ko` | 151 | 151 | MATCH |
| `mux_switch.ko` | 37 | 37 | MATCH |
| `tcpc_class.ko` | 95 | 95 | MATCH |
| `tcpc_mt6375.ko` | 80 | 80 | MATCH |
| `extcon-mtk-usb.ko` | 49 | 49 | MATCH |
| `pd_dbg_info.ko` | 26 | 26 | MATCH |
| **Total** | **495** | **495** | **MATCH** |

The exact stock vermagic is `5.10.198-android12-9-o-gde711a41f199 SMP preempt mod_unload modversions aarch64`. `tcpc_class` imports are provided by `pd_dbg_info`; `tcpc_mt6375` and `extcon-mtk-usb` import the expected Type-C class symbols from `tcpc_class` and/or `pd_dbg_info`. Those provider CRCs also match the consumer records.

## Limits and implications

- CRC compatibility is now closed for this seven-module USB/Type-C candidate set. Do not substitute modules from `.500`, CPH2423, Ace, or a different `.640` package; hashes and exact provider relationships matter.
- The CRC result does not prove which kernel modules are required for the smallest ACM path. `mux_switch`, TCPC and extcon are plausible role-selection dependencies, but hardware role switching remains untested.
- DT clock, reset, pinctrl, regulator, PHY, PMIC, TCPC and board-specific provider availability are separate probe dependencies. No stock module was loaded into WSL/QEMU or onto the phone.
- The `vmlinux-to-elf` base-address warning is retained. The CRC extraction is validated by counts, table bounds and 495 independent exact-module import matches, but the output ELF is an analysis reconstruction, not the original `.640` `vmlinux`.
- No matching `.640` source/build manifest was established. This binary result does not repair or modify the incomplete vendor source checkout.

## Evidence

- [Phase 15 validation summary](phase15-delivery/validation-summary.txt)
- [Reconstruction summary](phase15-delivery/reconstruction-summary.txt)
- [Phase 15 kernel/module CRC execution log](logs/AURA_Phase15_KernelABI_20261209.txt)
- [Phase 14 exact `.640` boot/vendor_boot provenance](AURA_PHASE14_OFFLINE_BOOT_IMAGE_IMPLEMENTATION.md)
- Tool release: [PyPI vmlinux-to-elf 1.4.0](https://pypi.org/project/vmlinux-to-elf/1.4.0/)
