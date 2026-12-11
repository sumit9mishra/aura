# AURA Heavy Engineering Execution Results

**Updated:** 10 December 2026, 10:24 IST  
**Scope:** Phase 28A.1 offline engineering continuation, exact `.640` read-only inspection, and read-only phone preflight. No firmware, phone settings, partitions, or boot chain were modified.

## Result

**Physical AURA boot remains NO-GO.** The engineering work produced a compiled ARM64 guard and PID 1, deterministic initramfs builds, passing C and QEMU suites, a complete read-only inventory of the retained `.640` vendor/ODM/product EROFS images, and a new offline boot-image candidate. The candidate deliberately uses a disabled production thermal policy and therefore safe-halts before starting a Linux userspace. It is a packaging artifact, not a usable native Linux prototype or a physical-boot-ready image.

## Execution status

| Workstream | Status | Evidence and boundary |
|---|---|---|
| Debian/WSL development access | PASS | Debian 13.5 on WSL2 executed commands; GCC, AArch64 GCC, QEMU user/system, DTC, CPIO, LZ4, `dump.erofs`, Python and AOSP `mkbootimg` were available. No access-control bypass or package install was needed in this run. |
| Current phone baseline | PASS, read-only | One CPH2411 on OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, MT6895, kernel `5.10.198-android12-9-o-gde711a41f199`, slot `_b`, unlocked, Verified Boot `orange`, dm-verity enforcing, SELinux Enforcing, DTB/DTBO index 0. Battery full at 100%, 22.3 C, USB-powered. Thermal directory listing returned 47 zones this time; raw per-zone values were not queried. Serial and private IDs were omitted. |
| Exact EROFS inspection | PASS | Vendor 4,082 entries / 202 directories; ODM 3,975 / 162; my_product 958 / 100. All three image hashes match the retained partition manifest. 242 targeted configuration/policy records were indexed; 235 text files were saved for analysis and seven SELinux policy/checksum artifacts were recorded as metadata only. Firmware images were not extracted wholesale or changed. |
| Native ARM64 implementation | PASS for compilation/tests; PARTIAL as a device safety system | C thermal/power guard, mock watchdog abstraction, static ARM64 PID 1 and deterministic initramfs builder are under `research files/phase28a1-delivery/v04-prototype/native`. Production thermal policy is disabled; physical watchdog backend remains closed. |
| Acceptance testing | PASS in stated environments | 18/18 host C tests; 18/18 AArch64 C tests under `qemu-aarch64`; 5/5 full-system QEMU PID 1 cases; preserved Python host suite 98/98. QEMU used a generic Debian ARM64 kernel, not the MT6895 kernel. |
| Offline boot candidate | PARTIAL | New v0.4 image has a valid boot v4 structure, exact stock `.640` kernel, legacy LZ4 ramdisk, 4 KiB alignment and is below the 64 MiB `boot` partition capacity. It is unsigned (signature size 0) and has no demonstrated AVB/bootloader acceptance. |
| Kernel/source preservation | PASS | OnePlus kernel checkout remains at `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4` with clean status fingerprint `e3b0c442…`; incomplete vendor checkout was not edited and retains its existing status fingerprint `8de60367…`. Phase 25 archive SHA-256 remains `764f202053c2a52293cfe96b113ce77dd7c74b0b20c56d378908eeadc77b20a6`. |
| Physical boot and recovery | NO-GO | No image boot, flash, partition write, root operation, module insertion, watchdog open, sysfs write, reboot or Fastboot transition occurred in this run. Stock-image restoration has not been rehearsed. |

## Exact `.640` EROFS findings

Inventory JSON: `logs/AURA_Phase28A1_ERofsInventory_20261210.json` (SHA-256 `9bcf1216279c68fd6274e1d53726b2b88409e89031006cbc15dad8ed81010695`). The read-only inventory helper is `scripts/AURA_Phase28A1_ErofsInventory.py`. Selected configuration snapshot and source-file hashes are in `research files/05_SELinux_and_Vendor_Init/erofs_snapshot_20261210/manifest.json` (SHA-256 `7e0c32a89f0224bdd957b7979b4b7f70c89d1a40b8afffdf194aff8eadc5e084`). The exact text configuration copies are under that evidence directory; source images remain untouched.

Verified image hashes:

- `vendor.img`: 1,071,038,464 bytes; SHA-256 `196171f292e1617e2c9259aa9d30320880188117e31828d86ca30c4244465fef`.
- `odm.img`: 1,404,383,232 bytes; SHA-256 `5b0e61b9b429b5784d2d776c718cecfb527353634e61bcae0f7db06f430618e4`.
- `my_product.img`: 495,783,936 bytes; SHA-256 `0e8e17144ea9f0c9f1db935faf3afe0466cf581695aa496183c37fabd103aad6`.

The exact `vendor/etc/fstab.mt6895` identifies logical system/vendor/product/system_ext/ODM and Oplus partitions with `first_stage_mount`, slot selection and AVB options. This is Android's early-mount contract, not a native Linux fstab. Exact `vendor/etc/init/hw/init.mt6895.rc` imports Android connectivity, USB, project, AEE, modem, sensor and cgroup rc files; runs `mount_all --early` at line 169 and `mount_all --late` at line 197. Line 170 runs `tune2fs` on `/dev/block/by-name/userdata`. AURA must not import this Android init sequence or execute its userdata action.

The vendor USB rc creates ConfigFS gadget functions and binds `${vendor.usb.controller}` to the UDC when Android USB properties change. It is evidence of Android's configured path only; it does not prove a safe standalone gadget recipe. Do not run those property actions or write the role/UDC controls during AURA bring-up.

The vendor thermal service is Android `thermal_core`; `init.thermal_core.rc` starts it only when `ro.vendor.mtk_thermal_2_0=1`. It depends on Android init properties and service infrastructure. It cannot be treated as the native Linux thermal guardian. ODM contains compiled Android prebuilt SELinux policy and hash sidecars. Their presence does not make the policy usable by a non-Android PID 1; labels, policy inputs and Android init/property dependencies still need an explicit design.

Prior exact module/FDT work remains relevant: selected LVTS/NTC/PMIC provider modules and DT compatibles were mapped, with 145 kernel CRCs and three cross-module provider CRCs resolving. That is static ABI evidence; it does not establish that drivers probe, samples refresh, governors throttle, or thermal shutdown works in AURA.

### Thermal-policy and kernel-source follow-up

The extended `.640` snapshot also found encoded vendor thermal profiles and ODM temperature-control files. Static inspection of the exact `vendor/bin/thermal_core` binary shows it depends on Android libraries/properties, MediaTek MIPC and the Android thermal HAL socket; it reads vendor policy files and accesses thermal-zone/cooling-device plus MediaTek kernel sysfs. This service cannot be reused as a standalone Linux guardian. The vendor policy text is encoded, and its decoder/units were not established.

The ODM `sys_high_temp_protect_21862.xml` contains integer thresholds `480/460`, `510/490`, and shutdown `750`, but provides no unit or sensor domain; these values remain uninterpreted. The charging config under ODM path `21862` declares `PROJECT:=21642`, so it is not accepted as a validated CPH2411 profile. Full findings and file hashes are in `AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`.

The available OnePlus kernel source commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4` is for CPH2411 `.500`, not `.640`. In that source only, LVTS `get_temp` performs a direct register read and returns milli-degrees Celsius; raw zero becomes `THERMAL_TEMP_INVALID`, and the source has no sample counter. The same source's watchdog probe may change the timeout and ping an already-running watchdog; start/stop/restart write hardware. This improves understanding but is not enough to enable a production AURA sensor or watchdog policy for `.640`.

## Native implementation and test evidence

Source: `research files/phase28a1-delivery/v04-prototype/native/`. The guard validates CPH2411/OOS14 `.640` identity, exact DTBO hash, bounded policy fields, five canonical production sensor identities, units/ranges, monotonic freshness counters, battery and external-power state, and latches unsafe conditions. Reads use `O_NOFOLLOW`; relative paths reject traversal and resolved paths outside the configured sysfs root. Regression tests reject a symlinked policy and a sensor/power path symlink escaping the root. The policy shipped in the candidate is disabled because the actual five-sensor mapping, counters and board-approved operating thresholds are not established.

The PID 1 mounts early filesystems, applies limits and a cleared environment, refuses a shell, and uses no automatic restart after required-child failure. The watchdog mock has failure injection; the Linux watchdog backend returns `EPERM` without opening a device in current builds. There is no production poweroff/reboot action or independent physical abort path.

Latest native build/test log: `logs/AURA_Phase28A1_v04Native_BuildTest_20261210T023530Z.txt` (final on-disk SHA-256 `43004c2a9739856c33dec28cf582d4f8351d5499203239d47805e83c5d01af77`). It records 18/18 host tests and 18/18 AArch64 tests, static AArch64 binaries, production parser rejection of the synthetic one-sensor policy, and two byte-identical compressed production and QEMU initramfs builds. Production initramfs gzip SHA-256: `d05aa5d2aed729b33d24f89cbce0a2c7d28eacd537596d72794120c52b59d6cb`.

Full-system QEMU logs and serial captures are under `logs/AURA_Phase28A1_QemuPID1_20261210T023530Z/`. All five cases passed: production disabled policy safe-halts with no shell; synthetic healthy PID 1 stays healthy; required child exit latches and safe-halts without restart; synthetic overheat latches; missing sensor fails closed. These results validate the program logic against generic ARM64 `virt` hardware only. They do not validate MT6895, the stock kernel, CPH2411 thermal behavior, USB, poweroff, SELinux or bootloader handling.

The preserved Python suite was rerun: **98/98 PASS**, log `logs/AURA_Phase28A1_MasterMission_TestSuite_98_Final_20261210.txt`, SHA-256 `dd70afd07b59320e40b7d9fd00436a78af8e0eb9d7f9af833cb52130868dc634`.

## Offline v0.4 candidate

Delivery directory: `research files/phase28a1-delivery/v04-prototype/artifacts/v0.4-unapproved-20261210T024407Z/`.

- Boot candidate: `aura-cph2411-oos14-640-boot-v0.4-UNAPPROVED.img`, 21,278,720 bytes, SHA-256 `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`.
- Generic AURA ramdisk: `aura-v04-generic-ramdisk.cpio.lz4`, 855,446 bytes, SHA-256 `e89eb5e094118e03dbe55f85eac68cb76524f61b11e0e6a15ad6ef59fa1115cb`.
- Candidate log: `logs/AURA_Phase28A1_V04BootCandidate_20261210T024407Z.txt`, final on-disk SHA-256 `2874954cc1df87c39a0819cb6acba7957e131ef99e90985e6aa5acd54fa08a44`.
- The candidate retains exact stock kernel bytes and v4 metadata (`12.0.0`, patch `2024-10`); stock boot signature size was 4096 bytes and candidate signature size is 0. Stock `vendor_boot`, DTBO and vbmeta were hash-verified against the retained manifest and left unchanged.
- Fastboot previously reported `remote: unknown command` for `fastboot boot`; there is no proven non-writing temporary boot route. AOSP documents that the generic ramdisk is appended after the vendor ramdisk and can override `/init`, but exact OnePlus bootloader composition/acceptance remains untested: [AOSP generic boot](https://source.android.com/docs/core/architecture/partitions/generic-boot), [AOSP vendor boot](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions).

**The candidate is not a complete native Linux system.** It contains the AURA guard and PID 1 but no Debian root filesystem, systemd, udev, or mobile services. With the shipped disabled thermal policy it intentionally stops at safe halt. It is not approved for physical boot or flash.

## Recovery, blockers, and next engineering milestone

Confirmed stock `boot.img` is 67,108,864 bytes with SHA-256 `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea`, matching the reported 64 MiB `boot_b` capacity. That supports an offline restoration artifact check, not proof that a restore command, slot fallback, or hard-brick recovery works. No stock restoration was executed.

The minimum next engineering milestone is a **board-specific, entirely offline safety contract**: trace exact `.640` thermal sensor sysfs nodes and freshness semantics to the provider modules/DT; establish defensible operating thresholds from exact vendor policy and driver behavior; audit exact watchdog implementation and LK handoff; then extend QEMU fault tests around the resulting policy. Until those gates close, keep the candidate unapproved and the phone on stock Android. In parallel, add a separate Debian ARM64 rootfs only after a safe entry and shutdown/abort design exists; do not claim native Linux boot from the current PID 1 test.

Deferred: OnePlus kernel rebuild, actual MT6895 driver probe, SELinux policy integration, native USB diagnostics, stock-restore rehearsal, native display/touch, Wi-Fi/Bluetooth/audio/GNSS/cellular, and systemd rootfs integration. Host-side AURA Core, Developer Agent, Trade, HackLab, and Guardian prototypes have now been added as described below; they are not production mobile apps or device-integrated services. No active security test, market-data download, real financial transaction, or broker operation was performed.

## Phase 28A.1.2 checkpoint — 10 December 2026, 09:47 IST

### Live device baseline and preservation

Read-only direct ADB calls confirmed CPH2411 / OP5566L1 / MT6895, OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, kernel `5.10.198-android12-9-o-gde711a41f199`, slot `_b`, bootloader unlocked, Verified Boot orange, dm-verity enforcing, SELinux Enforcing, DTB/DTBO index 0, battery 100%/full at 22.1 °C on USB power. The thermal HAL status was 0 and returned two sets of temperatures; the filtered capture did not retain cache/current labels. These are Android HAL values, not raw AURA sensor inputs. Exported evidence contains no serial or IMEI: `logs/AURA_Phase28A1_LiveBaselineReadOnly_20261210T041046Z.txt`, SHA-256 `9457d79710c37289dc68e5b20f7f2324dc1f5fc2d92a89a5f45812b3f6db2aad`.

No phone state was changed. The exact stock boot image still hashes to `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea`; the isolated v0.4 image still hashes to `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`. Phase 12’s successful initramfs remains byte-identical at SHA-256 `2d05500a851cb6674a4103f69d21421560a56fabd28ebdc81ebc1977d88d15bc`. The preserved `.500` kernel source checkout remains clean. No incomplete vendor source checkout, original firmware, stock recovery artifact, Phase 12 output, or prior candidate was modified.

### Exact `.640` thermal-core result

The raw kernel `Image` from the retained stock boot was identified as `5.10.198-android12-9-o-gde711a41f199`; `vmlinux-to-elf` recovered 170,351 embedded symbols. A reconstructed symbolized ELF’s thermal function bytes were checked against the raw stock `Image`: the 64-byte starts for `temp_show`, `thermal_zone_get_temp`, and `of_thermal_get_temp` each match exactly once. The exact static disassembly proves `temp_show` invokes `thermal_zone_get_temp`, which invokes the zone provider `get_temp` operation synchronously under the thermal-zone mutex. This closes the framework-level question of whether this sysfs read path merely returns its own cached zone value.

It does not prove a fresh hardware conversion for all providers. The exact `.640` board NTC module has an initialization branch returning 25,000 m°C when a previous-value field is zero; provider-to-zone mapping, field semantics, freshness, encoded vendor policy, operating thresholds, and hardware shutdown behavior remain open. AURA production thermal limits stay disabled. The symbolized analysis ELF is preserved at `03_Thermal_and_Power/analysis_artifacts/AURA_CPH2411_OOS14_640_symbolized_kernel.elf` (57,782,254 bytes, SHA-256 `26f189b8f03d824cae8cfc8344c484acc022b87489f33d3e48427293bda0e599`). Detailed reasoning and evidence hashes are in `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`.

### Independent AURA application and service prototypes

New code is kept in the existing workstream folders:

| Component | Implemented prototype | Verified | Important limitation |
|---|---|---|---|
| AURA Core | Typed tool registry; short-lived app-scoped grants; append-only local audit tables; per-app SQLite state; bounded concurrent tasks and one-shot scheduler; local-only inference adapter | Grant expiry/scope, forbidden root/shell/live-order capabilities, app-store isolation, task collisions, local-backend gate | Inference interface only; no LLM model is installed. In-process Python broker is not a production OS security boundary. Persistent task scheduling and voice are absent. |
| Developer Agent | Bounded job state machine, workspace-contained artifacts, SHA-256 provenance, test gate, explicit human acceptance, separate review manifest | Path-escape rejection, failed-test gate, acceptance gate, manifest creation | It does not compile or execute generated code. True OS sandbox, installation, signing, rollback, and persistent job records remain future work. |
| AURA Trade | CSV OHLCV validation; lagged SMA signal; walk-forward scoring; capped long-only paper backtest; stop/target handling; deterministic circular block bootstrap; separate manifest, SVG icon, and CLI desktop entry | Synthetic test series and 10,000 reproducible bootstrap paths | One-symbol CSV at a time; no NSE/BSE feed, licensed history, market repo, app GUI, account portfolio, broker API, or real-order capability. |
| AURA HackLab | Explicit time-bounded IP/CIDR scope; single TCP-connect diagnostic; 1 request/sec limit; isolated audit database; separate manifest, SVG icon, and CLI desktop entry | Authorization, expiration, rate limit, audit and Core grant integration; socket mocked | No active probe was sent. No scope is configured; no port enumeration, exploit, public target, or mobile packet capture is present. |
| AURA Guardian | Deterministic telemetry freshness/plausibility and workload-admission model; synthetic/fallback readings fail closed | Unvalidated policy, missing/stale/fallback inputs, resource limits, warning and critical decisions | Host policy model only; no device service, thresholds, emergency shutdown, watchdog control, or hardware writes. |

Trade and HackLab have different package IDs, launcher IDs, data locations, permissions, desktop entries, and SVG icons. The launchers are CLI stubs, not mobile graphical interfaces. AI can request only registered app tools through a valid grant; Trade’s exposed tool is a fixed-parameter paper backtest and HackLab’s active tool requires both a grant and live target authorization. No shell, root, device-write, live-order, or unscoped-scan capability is registered.

Acceptance log: `logs/AURA_Phase28A1_SubsystemPrototypeTests_20261210T042808Z.txt`, SHA-256 `f83bedf8e4d31905ee43b4c82dedb9280939113cf62045cf8dda2aa3c9e669e9`; **19/19 PASS**, with no database-resource warnings. The suite includes malformed thermal-policy and invalid-port cases, and uses temporary databases, synthetic market data, documentation-only IP addresses, and mocked sockets. It is host Python acceptance only, not QEMU or phone validation.

Source/asset checksum manifest: `20_Testing_and_Validation/AURA_Phase28A1_SubsystemPrototype_SHA256SUMS.txt`, SHA-256 `bcf102b8b9fe84c0d3b4e6e28f7855199148d7882a6ce664c97452fbb95440e5`.

### Current physical readiness and next milestone

**Physical boot remains NO-GO.** Exact `.640` thermal sysfs reads call provider callbacks, but sensor-to-zone selection and provider freshness remain unknown; board temperature can return a 25 °C initialization fallback; thermal policy remains encoded; HAL temperatures do not establish raw limits; watchdog timeout/LK handoff and abort behavior remain unverified; SELinux/vendor-init transition, native USB, and stock restoration are not exercised. The candidate remains unsigned and unapproved.

The earliest defensible next milestone is a **board-specific offline safety contract**: identify exact active thermal zone names and their `.640` provider modules/DT wiring; understand the board-temp fallback and callback errors; decode vendor policy and units; establish conservative thresholds plus stale/missing-sensor behavior; and independently prove watchdog ownership and a non-destructive abort path. Then extend the existing fault-injection QEMU acceptance. Do not promote HAL severity arrays or ODM integers into AURA limits.

## Phase 28A.1.3 continuation - live device refresh, host verification and MT6895 Linux path - 10 December 2026, 10:24 IST

### Execution boundary and preserved work

A direct `wsl.exe -d Debian -- ...` probe returned `Wsl/E_ACCESSDENIED`, including through the supported elevation path. I did not change host security settings or repeat the same attempt. No phone state, partition, boot slot, firmware, kernel checkout, or Phase 12 artifact was changed. The current shell cannot execute the existing Debian build/QEMU environment, so this checkpoint does not claim a new C build or QEMU pass.

Created `scripts/AURA_Phase28A1_ResumeEngineering.sh` as the one-command continuation requested for the existing Debian terminal. `bash -n` passed using Git for Windows; the script has not been executed in Debian. `--resume` verifies preserved hashes and reruns the host suites, rebuilding native/QEMU artifacts only if the accepted source snapshot is missing or changed. `--full` reruns the read-only EROFS integrity/index/config snapshot, host suites, native C and AArch64 builds, deterministic initramfs creation, generic QEMU PID 1 cases, and produces a new timestamped offline candidate labeled unapproved. It uses no ADB/Fastboot, root, sudo, reboot, or partition commands.

### Fresh read-only device evidence

ADB remained authorized in the existing Android session. Fresh redacted evidence is in `logs/AURA_Phase28A1_LiveDeviceReadOnly_20261210T044232Z.txt` (SHA-256 `5be84b0335c4fd8008bdd340f9e264ef8031929e34953a965ff3ff4d0acd6557`) and `logs/AURA_Phase28A1_UsbAndPstoreReadOnly_20261210T045244Z.txt` (SHA-256 `dcf1bfd43c5eb0e039e08cb1ff1609540c05c4de112363451fa393dbd18443f0`). The collection intentionally did not request serial, IMEI, or other private identifiers.

Confirmed from device properties: model/product CPH2411, device OP5566L1, system device `ossi`, board `k6895v1_64`, platform MT6895, `ro.boot.prjname=21862`, OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, 2024-10-05 patch, kernel `5.10.198-android12-9-o-gde711a41f199`, active slot `_b`, boot lock property 0, vbmeta state unlocked, Verified Boot orange, dm-verity enforcing, SELinux Enforcing, DTBO index 0. The read-only `oem_unlock_allowed` setting returns null and is not an eligibility proof. Battery reports full / 100%, USB powered, 22.7 C.

The accessible ThermalHAL reports status 0. Its current set reads CPU/GPU/NPU 34.592 C, battery 22.9 C, skin 27.852 C and power amplifier 28.743 C; its separately labeled cached CPU/GPU/NPU values are 62.664 C. HAL temperatures and thresholds are not raw driver sensor values and do not establish an AURA safety policy. The kernel exposes 51 thermal-zone and 11 cooling-device directories, but the ADB shell is denied access to raw type/temp/current-state attributes. No root escalation was attempted.

Read-only USB inventory shows UDC names `11201000.usb0`, `11211000.usb1`, and `dummy_udc.0`, with two corresponding role-switch entries. `/sys/kernel/config/usb_gadget` is absent. Type-C and pstore directory listing is denied; `/dev/pmsg0` is write-only to the shell and `/dev/kmsg` is root-only. Modules visible include `board_temp`, `soc_temp_lvts`, `mtk_wdt`, `mtu3`, `tcpc_mt6375`, `extcon_mtk_usb`, and `mt6375_battery`. This confirms Android-side availability only; it does not establish a native gadget or readable panic-log path.

### New MT6895 native Linux reference and exact-device gap

The [MT6895-Mainline Linux tree](https://github.com/MT6895-Mainline/linux/tree/6.18-mt6895-oplus-qqcandy) has a published `6.18-mt6895-oplus-qqcandy` branch, and the [rootfs README](https://github.com/MT6895-Mainline/rootfs/blob/main/README.md) documents matched Image, DTB, modules, and Mobian/Debian-family rootfs builds. The [qqcandy device profile](https://github.com/MT6895-Mainline/rootfs/blob/main/devices/qqcandy.conf) names the board DTS and required modules. The [board DTS](https://raw.githubusercontent.com/MT6895-Mainline/linux/6.18-mt6895-oplus-qqcandy/arch/arm64/boot/dts/mediatek/mt6895-oplus-qqcandy.dts) identifies its source projects as OPLUS 21143 and 22801 (OPPO K10 / OnePlus Ace Racing Edition), while this CPH2411 reports project 21862. The DTS is therefore useful for shared MT6895 driver patterns only; its board-specific device tree, reserved memory, GPIO, charger, touch, UFS and partition data are not portable as-is.

The rootfs README says the qqcandy kernel embeds a pinned initramfs via `CONFIG_INITRAMFS_SOURCE`, forces `rdinit=/xinit`, and has no verified external Android header-v4 ramdisk route. It also states that the builder does not pack boot images or flash devices. This is a material caveat for AURA v0.4: correct boot-v4 packaging and matching the stock LZ4 prefix do not prove that the `.640` Android kernel/bootloader will execute the substituted ramdisk. The current candidate remains a packaging experiment until that path is established. The DTS marks its initial milestone as basic boot and defers display/touch to later milestones; its comments also describe board-specific watchdog and no-UART debugging behavior. These are peer-device source statements, not CPH2411 runtime facts.

The inspected kernel and rootfs URLs are moving branch references, not immutable kernel commit URLs; the GitHub rendered/API view did not expose a current kernel commit in this research pass. The qqcandy profile does pin its initramfs revision to `7f0003d39e7b8e91e0ce45b0d337563e6662cf8f`. Before any local port, resolve and record immutable commits for the kernel, rootfs and initramfs repositories. No peer repository was cloned into or substituted for the preserved OnePlus source checkout.

### Acceptance and integrity

The existing Windows host Python 3.13.5 rerun passed 98/98 master-suite tests (log `logs/AURA_Phase28A1_MasterMission_TestSuite_Windows_20261210T045500Z.txt`, SHA-256 `42e3681846365b2ea3f31ca505c8ab878da715f98bce0ae808dd2aa1ef32b4b2`) and 19/19 AURA subsystem tests (log `logs/AURA_Phase28A1_SubsystemPrototypeTests_Windows_20261210T045700Z.txt`, SHA-256 `a5129e48f8d5c7020708dca397ca74163844f9a944a3a673d1d056a206fb6b31`). A first subsystem capture was affected by PowerShell stderr handling; the clean rerun recorded exit 0 and `OK`. These are host tests, not QEMU or device evidence.

The 28-file source/asset SHA-256 manifest now hashes to `e3bb810c7a0c5ffd8ac7b7aae0299e40b57b39dfaf3028701fea221742e1b047`. Independently rechecked preserved artifact hashes: Phase 12 initramfs `2d05500a851cb6674a4103f69d21421560a56fabd28ebdc81ebc1977d88d15bc`; exact `.640` stock boot `69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea`; retained unapproved v0.4 image `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`.

**Physical boot remains NO-GO.** The exact project-21862 device tree, raw thermal interface, safe normal thresholds, `.640` watchdog handoff, independent abort, SELinux/native init behavior, external ramdisk behavior and tested restoration remain unresolved. The next offline milestone is a CPH2411-specific MT6895 kernel/DTB/initramfs build using the peer tree only as a reference, followed by a reviewed safety and recovery gate.

## Independent boot-candidate structure recheck - 10 December 2026

**PASS (offline structure and integrity only).** A separate Windows-side parser re-read the retained stock and unapproved candidate boot-v4 headers and hashed the component byte ranges. Evidence: `logs/AURA_Phase28A1_CandidateStructureReadOnly_20261210T050937Z.txt` (SHA-256 `87ad4832eaa3a1d28c0dd147c28b74bb7405b13d85bd1e374b6da1ae4fe77ba6`). Candidate header v4 / size 1,584; encoded OS and patch `0x1800018A` (12.0.0 / 2024-10); kernel 20,414,992 bytes and byte-identical to retained stock (`ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f`); ramdisk 855,446 bytes, legacy LZ4 magic `02214c18`, SHA-256 `e89eb5e094118e03dbe55f85eac68cb76524f61b11e0e6a15ad6ef59fa1115cb`; unsigned signature size 0; image size 21,278,720 bytes, 4 KiB aligned and below 64 MiB. Candidate SHA-256 remains `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`. This does not establish AVB/OEM acceptance, OnePlus bootloader compatibility, initramfs execution, or recovery after boot. Physical boot remains **NO-GO**; the candidate remains explicitly unapproved.


## Phase 28A.1.4 - completed Debian offline run - 10 December 2026, 10:59 IST

**Overall offline result: PASS.** The user executed AURA_Phase28A1_ResumeEngineering.sh --full from the existing Debian terminal. The complete log is logs/AURA_Phase28A1_ResumeEngineering_20261210T052610Z.txt (SHA-256 4731a97e918d2a423d416b846eb065c3e3e411970062d93bd30cfd1ba7f372fd); its matching .sha256 sidecar was also checked. Debian 13.5 / WSL2 was used. The run explicitly records NO_PHONE_COMMANDS=1.

### Exact firmware inspection and Android init evidence

Read-only fsck.erofs and inventory stages passed for retained vendor.img (1,071,038,464 bytes; 4,082 entries; 202 directories; 286 selected entries; SHA-256 196171f292e1617e2c9259aa9d30320880188117e31828d86ca30c4244465fef), odm.img (1,404,383,232 bytes; 3,975 entries; 162 directories; 1,813 selected entries; SHA-256 5b0e61b9b429b5784d2d776c718cecfb527353634e61bcae0f7db06f430618e4), and my_product.img (495,783,936 bytes; 958 entries; 100 directories; 0 entries selected by the targeted config filter; SHA-256 0e8e17144ea9f0c9f1db935faf3afe0466cf581695aa496183c37fabd103aad6). The targeted config/index snapshot is research files/05_SELinux_and_Vendor_Init/erofs_snapshot_resume_20261210T052610Z (272 files, 34 directories); its manifest SHA-256 is da14b90b1bef031bd8b5d661b3d8466aa696a2d4b581f9b00417b97ce4dbd554. Inventory JSON SHA-256: 9bcf1216279c68fd6274e1d53726b2b88409e89031006cbc15dad8ed81010695; EROFS inspection log SHA-256: 2367e24a64a3c0dd0f7b172b61ecba0c07dd00a543577c14db10fe0a65d48096.

The fresh snapshot verifies the exact vendor RC dependency pattern. init.mt6895.rc imports property-selected connectivity/sensor/modem files, init.mt6895.usb.rc, and Android project/cgroup/AEE files; it runs Android mount_all stages and contains e2fsck/cache/nvcfg actions plus a tune2fs command against /dev/block/by-name/userdata. It must not be imported by AURA. The USB RC builds Android ConfigFS functions and uses Android properties/UDC binding. thermal_core is an Android property-triggered service with thermal_socket. Wi-Fi, Bluetooth and GPS RCs insert property-selected vendor modules after the Android connsys-ready property; ODM touchDaemon configures Android /data paths and device-node permissions. These establish vendor dependencies, not a standalone native-Linux recipe. Exact file hashes and line evidence are in AURA_CPH2411_OOS14_640_INIT_SELINUX_DEPENDENCY_MAP.md.

### Build and acceptance results

- Python master suite: 63 tests passed; run log logs/AURA_Phase28A1_MasterMission_TestSuite_Resume_20261210T052610Z.txt, SHA-256 d3fa81dc8c37067ddb4525d7b532eba508f29ef79cb312a344443d30343dcec9.
- AURA subsystem suite: 19 tests passed; run log logs/AURA_Phase28A1_SubsystemPrototypeTests_Resume_20261210T052610Z.txt, SHA-256 34a3fb400d7a2c1df48b54ff58b2a2f64398e39ac54717889c0bed9850c24b9e.
- Native C safety/ABI tests: 18/18 on host and 18/18 in statically linked AArch64 execution via qemu-user. Production ARM64 guard, PID 1, and QEMU-only test binaries compiled as static ARM64 ELF executables.
- Production initramfs raw CPIO: 1,422,708 bytes; deterministic gzip: 601,244 bytes. The build script regenerated each production and synthetic QEMU archive and byte-compared the gzip outputs; all checks passed. Production policy remains disabled and PID 1 fails closed without launching a shell. Synthetic thermal inputs are confined to QEMU test images.
- Full-system generic ARM64 QEMU PID 1 acceptance: 5/5 PASS (disabled production policy safe-halts; synthetic healthy path; required-child exit latches; thermal trip latches; missing sensor fails closed). The test kernel is Debian generic ARM64, SHA-256 0c57da85c644612106cba32d3528151c73b752ad72eb0f20b898f677406e5e65, not the OnePlus kernel or MT6895. QEMU timeout exits are expected by the harness; serial markers matched each acceptance case.

Native build log SHA-256: a10a99198d5f1b206ddd31ac93323a92de24f51b6307ed26ddbf939143064853. Candidate build log SHA-256: 7495a4c5b9af88c139d7463e4cb99984820d8b54a0ca41bc9b7f0e7181bd0313.

### Candidate and preservation

A new isolated candidate and LZ4 ramdisk were delivered at research files/phase28a1-delivery/v04-prototype/artifacts/v0.4-unapproved-20261210T052927Z. The image is 21,278,720 bytes, header v4, 4 KiB aligned, below the recorded 64 MiB boot capacity, unsigned (signature size 0), and SHA-256 aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0. Its generic LZ4 ramdisk SHA-256 is e89eb5e094118e03dbe55f85eac68cb76524f61b11e0e6a15ad6ef59fa1115cb. It exactly reproduces the prior candidate; no OEM signing, AVB acceptance or physical execution is claimed.

The successful Phase 12 initramfs hash (2d05500a851cb6674a4103f69d21421560a56fabd28ebdc81ebc1977d88d15bc), stock .640 boot hash (69931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea), and Phase 25 QEMU baseline hash (764f202053c2a52293cfe96b113ce77dd7c74b0b20c56d378908eeadc77b20a6) remain unchanged. The OnePlus kernel repo remains at HEAD 6cb69107b8155aa2de3bbfc262a73d4fef61a5d4 with clean-status fingerprint e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. The incomplete vendor checkout remains at its previous status fingerprint 8de60367c628c245ce6150a4f4a4d142aeb04a26ce44a66c12d3fdeb59f09c14; its HEAD is 13ad47ca8d7340a4f41abe8a62c962c33f62739d. No repository was reset or repaired.

### Remaining delivery and physical gates

The production CPIO/gzip and compiled executables are in the Debian experiment directory /home/sumit/AURA/experiments/phase28a1-heavy/v04-native/runs/20261210T052840Z/build. Windows access to the WSL UNC share returned Access Denied, so those build files have not yet been copied into the C:\AURA delivery tree. A non-root, no-phone publisher is ready at scripts/AURA_Phase28A1_PublishV04Artifacts.sh (SHA-256 caf415ce1b84582aa4d85f544b388a18487886c4c334e73d9b1776a01d5ce2f9; bash -n PASS). Run from Debian: bash /mnt/c/AURA/scripts/AURA_Phase28A1_PublishV04Artifacts.sh.

**Physical boot remains NO-GO.** This successful run validates host code and generic QEMU behavior only. It does not resolve the project-21862 DTB/DTBO port, exact thermal sensor contract, hardware watchdog handoff/abort, external ramdisk acceptance, SELinux/native init integration, hardware enablement, or stock restoration on the phone.


## Phase 28A.1.4 publication completed - 10 December 2026, 11:21 IST

The user ran the prepared publisher from Debian. It reported PUBLISH=PASS and NO_PHONE_COMMANDS=1. Evidence log: ../../logs/AURA_Phase28A1_PublishV04Artifacts_20261210T055052Z.txt, SHA-256 2423e4c5774324bb3c112dcca5744fcb30aa16337f03828b479daccb6abac9c0.

Twelve files are now delivered under research files/phase28a1-delivery/v04-prototype/artifacts/v0.4-native-build-20261210T052840Z. The publisher ran sha256sum -c successfully for all binaries, archives and README. The SHA256SUMS file hashes to 93598391cea55a3b669a2176200bfab69f35ccfa1f634347a5027b726cd222fd. The raw production CPIO (1,422,708 bytes) hashes to 25db8dd72898f9b1c42648f65c1450a5885ff2ef359b3766ac77fae0a254bbb6; gzip (601,244 bytes) hashes to d05aa5d2aed729b33d24f89cbce0a2c7d28eacd537596d72794120c52b59d6cb. Production aura-guard and aura-init are static AArch64 Linux ELF executables. QEMU-only synthetic test images are marked in the delivery README and must not be used as device initramfs.

The published artifact hashes match the run manifest for all components recorded there. This closes the host-side delivery gap only. No device operation occurred, and physical boot remains **NO-GO** pending exact-device DT, thermal, watchdog/abort, boot composition, SELinux/init and stock restoration gates.
