# AURA Resume State

**Last checkpoint:** 10 December 2026  
**Current task:** Phase 28A.1 continuous engineering mission; exact `.640` watchdog module and live-binding checkpoint.

## Device and safety state

- Last read-only ADB observation: CPH2411 / MT6895, OOS14 `.640`, Android 14, slot `_b`, unlocked, Verified Boot orange, SELinux enforcing, battery 100%/full at 25.3 °C.
- No device operations occurred in this checkpoint. Do not infer a fresh state from the log; revalidate read-only before any later controlled operation.
- No root, reboot, Fastboot transition, setting change, flash, partition write, data mount, module insertion, thermal sysfs write, watchdog open or USB gadget activation occurred.
- Physical AURA boot remains **NO-GO**.

## Work completed in this checkpoint

- Read the complete attached mission prompt in `C:\Users\sumit\.codex\attachments\fda4271c-99e7-403b-9736-4affb1e1c940\Pasted text.txt`.
- Inspected preserved v0.3 PID1: lines 134 onward mark thermal unknown, but lines 143–203 start/restart interactive `/bin/sh` indefinitely. v0.3 was not modified.
- Parsed selected retained `merged-00.dtb`: 42 thermal zones; `soc_max` critical trip 116500 m°C; static sensor mappings remain in Phase 28A.1 report.
- Added `phase28a1-delivery/v04-prototype/aura_v04_guard.py` and tests. 33/33 passed against synthetic sysfs fixtures. Log: `../../logs/AURA_Phase28A1_v04Guard_Tests_20261210.txt`, SHA-256 `edb0a2390b79af7c50216a84940881c4a60143969aa2b7bcbab51b542f331a23`.
- Created boot, thermal, v0.4, test, physical readiness, blocker, index and master-control docs. See `AURA_RESEARCH_INDEX.md`.
- Target compiler/QEMU/ADB/Fastboot not found on the current Windows PATH or checked project tool locations. WSL had previously failed with `Wsl/E_ACCESSDENIED`; no security bypass was used.

## Exact resume actions

1. Continue offline research and inspect exact `.640` vendor ramdisk/init/thermal configuration without changing original artifacts.
2. Determine an authorized supported way to make the Debian build environment available; do not bypass WSL application/OS restrictions.
3. Derive exact sensor paths/units, freshness semantics, vendor normal limits and watchdog ownership from source/artifacts.
4. Port the guard into a protected target PID 1 and add bounded process supervision/real failure handling only after those contracts are known.
5. Build twice and run QEMU fault injection, then update readiness. Do not perform persistent phone boot writes in this mission.

## Important limitations

The new Python guard is not in v0.4 initramfs and has no real shutdown, reboot or watchdog backend. A sysfs read timestamp is not proof of a fresh hardware conversion. Test thresholds are synthetic. No real thermal policy exists; do not invent one.

## Exact watchdog artifact/runtime checkpoint — 10 December 2026

- Exact retained `.640` `vendor_boot.img` contains `mtk_wdt.ko`; CPIO says no module dependencies and `modules.load` index/line 15. Isolated copied module SHA-256: `61903b20a3f8d6024c3ff218c8c63b77de912739b5d17e745b711ab346ee4472`.
- Exact kernel ABI audit: **29/29 `__versions` CRC imports match** the `.640` stock export tables; `vermagic` matches `5.10.198-android12-9-o-gde711a41f199`. Module legacy alias matches the DT node's secondary compatible.
- Fresh read-only ADB confirms `mtk_wdt` loaded; `watchdog0` maps to `1c007000.watchdog` and driver `mtk-wdt`. Timeout/module parameter sysfs absent; `uevent` read denied. `/dev/watchdog0` was not opened; no ioctl/write/module insertion or device state change.
- The module binary includes reset-controller code. Correct TOPRGU reset behavior for MT6895 still needs exact source/match-data review; do not infer safety from the binary strings or CRC match.
- Exact `.640` watchdog source is not present in the local workspace. The public OnePlus MT6895 branch is Android 12.1/Ace Race. Upstream comparison shows `mtk_wdt` may set `WDOG_HW_RUNNING` and reconfigure an enabled WDT during probe, with Android common core conditionally pinging it until userspace opens it. This is not asserted as exact `.640` behavior. Exact source, reset match data and LK handoff remain unresolved.
- Combined suite **40/40 passed**, 1.222 s. Evidence inventory/ABI/runtime files and hashes are recorded in `AURA_PHASE28A1_ENGINEERING_RESULTS.md`; combined log SHA-256 `20AC1ED98B3FC14B7F81447FB5CAC8612287A4080053FEC384C47A7ACCAE3589`.
- FDT audit now preserves watchdog `compatible`/`reg` and the `reboot-mode` child's offset/mask/reason constants. A new regression covers all 3 retained candidates. Phase 28A.1 tests pass 21/21; v0.4 prototype tests pass 40/40; full suite **61/61 passed**. Combined log `../AURA_Phase28A1_AllTests_20261210.txt`, SHA-256 `15E1DE6B8D3CFF287216AE122B5CEE8BECCCE27AE6F4D0F04372C0F75BAD1DCF`. JSON audit `../AURA_Phase28A1_Selected_FDT_Watchdog_Audit_20261210.json`, SHA-256 `A3DB58E1B3E5C629674618EF20AA80E2A9650540770B8E091B34189817E72C99`.
- **Current decision: NO-GO remains.** Next: audit the precise downstream `.640` WDT source plus LK boot-running handoff without opening the node; resolve watchdog lifecycle and reset behavior offline, then proceed with PID1 only once thermal and recovery gates are met. Do not start physical boot.

Generic source background: the exact config has `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y`, `CONFIG_WATCHDOG_OPEN_TIMEOUT=0`; Android common 5.10 `watchdog_dev.c` can auto-ping a pre-running watchdog when its driver says it is already running. This does not prove the exact MT6895 driver's flag or LK state: https://android.googlesource.com/kernel/common/%2B/refs/tags/android12-5.10-2024-05_r8/drivers/watchdog/watchdog_dev.c


## Latest resume checkpoint — Phase 28A.1.1 — 10 December 2026, 05:36 IST

- Current live phone state from sanitized, read-only ADB: CPH2411 / MT6895 / project 21862; OOS14 `.640`, Android 14, kernel 5.10.198, slot `_b`, unlocked/orange, verity and SELinux enforcing, DTB/DTBO index 0. Battery 100%/full at 23.4 C; USB-powered. No device changes were made.
- Android Thermal HAL status 0 at capture; its current and cached readings differ. HAL severity thresholds are documented but are not treated as raw Linux temperatures or AURA safety limits. `/sys/class/thermal` listed 51 zones and 11 cooling devices; shell access to raw zone values remains unavailable.
- Static exact `.640` thermal module chain is mapped, including LVTS `oplus_project` cross-partition dependency. 145 kernel and 3 cross-module CRCs resolve. This does not validate native probe, sample freshness, governor or emergency shutdown.
- New `phase28a1-delivery/v04-prototype/aura_v04_supervisor.py` and 18 tests implement a host state-machine model. The service launcher/actions are injected; default shutdown is disabled. It is not Linux PID 1 or an initramfs.
- Deterministic test runner reports **84/84 PASS**: 21 Phase 28A.1 and 63 v0.4. Log SHA-256 `18AF948E6E349940FD50244A5A84D0D5DE76341D7E203942A0F4DCF9027C350D`.
- WSL still returns `Wsl/E_ACCESSDENIED`; no bypass attempted. ADB is at `C:\platform-tools\adb.exe`; Python works; no AArch64 compiler, QEMU, mkbootimg or dtc was found on PATH/project root.
- Phone was not rebooted, rooted, written, flashed, or placed in Fastboot/recovery. Watchdog node stayed unopened. Preserve NO-GO.

### Next work, in order

1. Inspect retained `.640` thermal/NTC/PMIC module binaries and any exact product thermal policy files read-only; resolve which observed HAL thresholds are policy-only and whether the kernel driver exposes any conversion counter or freshness marker. Do not assume timestamps prove freshness or adopt limits.
2. Inspect existing vendor_boot ramdisk init/SELinux files with the existing safe parser and report collisions, required early module loading and missing vendor services; do not extract into or mutate original firmware.
3. Continue protected supervisor design with mock-only failure paths; keep shutdown and watchdog actions disabled until exact platform semantics and board safety limits are demonstrated.
4. Restore an authorized build environment without bypassing WSL controls; then build a small ARM64 PID1 and run QEMU fault tests.
5. Revisit physical boot only after thermal, watchdog, SELinux, USB, abort and tested stock recovery gates pass.

Detailed evidence and code paths: `AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md`.


## Latest continuation checkpoint — EROFS inventory / 98-test suite — 10 December 2026

- Read-only firmware inspection identified exact `vendor.img`, `odm.img` and `my_product.img` as EROFS at offset 1024; all three whole-image SHA-256 values match the retained partition manifest. Host inventory explicitly refuses unsupported EROFS parsing; no image was extracted, rewritten or expanded.
- A generic read-only Android sparse view and two format/manifest inventory helpers were added and tested. These tools do not parse the EROFS vendor/ODM images. Details and hashes are in context Section 49 and `AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md`.
- Read-only ADB vendor/init filename scan returned no devices; a second `adb devices` was empty. Last verified phone baseline remains the 05:36 IST Section 48 snapshot, not a newly verified present state. No device action occurred.
- Latest deterministic suite is **98/98 PASS**; log `../../logs/AURA_Phase28A1_MasterMission_TestSuite_98_20261210_2.txt`, SHA-256 `C4B4BFFF57A55B96D0B999B3FF7339453A8B229CDC351EDDB5F933F9FBED9051`.
- Remain **NO-GO** for physical Linux boot. Continue architecture/roadmap consolidation and inspect exact vendor/ODM files when ADB is reconnected or a supported EROFS parser is available. Do not bypass WSL, and do not write/boot the phone.

## Latest synthesis checkpoint � 10 December 2026

- Verified the native Linux roadmap draft is complete. Added the relative 30-day execution roadmap and separate Developer Agent, Trade, HackLab and Guardian architecture documents, plus an execution summary. All new documents are in research files; index entries are in AURA_RESEARCH_INDEX.md.
- These are planning/design artifacts. No new code was added in this synthesis step, no tests were run, and no app/service is claimed to be implemented. Earlier host suite remains **98/98 PASS**, log SHA-256 C4B4BFFF57A55B96D0B999B3FF7339453A8B229CDC351EDDB5F933F9FBED9051.
- Supersedes the older 84/84 count in historical sections only; those earlier logs remain preserved. The 05:36 IST ADB snapshot is still the last verified phone state; subsequent vendor-policy query failed because ADB had no device.
- Current blockers: EROFS content inspection; WSL Wsl/E_ACCESSDENIED; no current ADB session; no native thermal/watchdog/recovery proof; no ARM64 PID 1/QEMU run; no physical boot.
- Immediate next engineering task: read-only inventory of exact .640 EROFS vendor/ODM/product contents, followed by exact init/SELinux/module dependency mapping. Resume by reconnecting ADB when available or using a supported EROFS reader in the existing isolated workspace. Preserve the incomplete kernel checkout and firmware.
- Physical AURA boot remains **NO-GO**. This checkpoint performed no phone command, reboot, bootloader transition, flash, partition write, root, module insertion, watchdog open or hardware-control write.
- Full status and handoff: AURA_FINAL_EXECUTION_SUMMARY.md; roadmap: AURA_30_DAY_EXECUTION_ROADMAP.md; design documents: AURA_DEVELOPER_AGENT_DESIGN.md, AURA_TRADE_ARCHITECTURE.md, AURA_HACKLAB_ARCHITECTURE.md, AURA_GUARDIAN_ARCHITECTURE.md.

## Current resume point — Phase 28A.1 heavy engineering — 10 December 2026, 08:13 IST

**Use this section as current; earlier blockers in this file are historical.**

1. Work in `C:\AURA`; Debian WSL2 is executable through supported `wsl.exe -d Debian -- ...` with approved elevation. No bypass was used. Do not treat the old Wsl/E_ACCESSDENIED note as current.
2. Latest read-only phone log: `logs/AURA_Phase28A1_ReadOnlyADBRefresh_20261210_081337.txt` SHA-256 `0f4aabaedad17f39efbf2cc1fe85cb3610c291456fb7b50dc214b27a3985e512`. Phone is CPH2411, OOS14 `.640`, slot `_b`, unlocked/orange, verity enforcing, SELinux Enforcing, 100% battery at 22.3 C, USB-powered. No state changes.
3. Latest exact EROFS inventory JSON: `logs/AURA_Phase28A1_ERofsInventory_20261210.json` SHA-256 `9bcf1216279c68fd6274e1d53726b2b88409e89031006cbc15dad8ed81010695`. Extended selected configuration snapshot manifest: `research files/05_SELinux_and_Vendor_Init/erofs_snapshot_20261210_v2/manifest.json` SHA-256 `b00b085440a4ca45be654f478f90bf36edfcb5be09dc014c7d59dc730139437e`. Original EROFS images untouched.
4. Thermal and watchdog source analysis: `research files/03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`. The available clean CPH2411 kernel source is `.500`, not `.640`; policy units and exact `.640` freshness semantics remain unresolved. Thermal guard config stays disabled and physical watchdog backend stays closed.
5. Latest native source run is `/home/sumit/AURA/experiments/phase28a1-heavy/v04-native/runs/20261210T023530Z`; build log `logs/AURA_Phase28A1_v04Native_BuildTest_20261210T023530Z.txt`, final SHA-256 `43004c2a9739856c33dec28cf582d4f8351d5499203239d47805e83c5d01af77`. Results: 18/18 host C + 18/18 ARM64 C, deterministic initramfs, 5/5 QEMU PID 1 scenarios. QEMU is generic ARM64 virt only. Python suite 98/98, log SHA-256 `dd70afd07b59320e40b7d9fd00436a78af8e0eb9d7f9af833cb52130868dc634`.
6. New candidate: `research files/phase28a1-delivery/v04-prototype/artifacts/v0.4-unapproved-20261210T024407Z/aura-cph2411-oos14-640-boot-v0.4-UNAPPROVED.img`; SHA-256 `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`. It includes the stock kernel and fail-closed AURA PID 1, but no Debian rootfs/systemd; signature absent; not AVB-tested; not approved for physical boot.
7. Kernel source remains clean at `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`. Incomplete vendor source checkout remains untouched. Phase 25 archive unchanged.
8. Physical boot remains **NO-GO**. No boot/flash/partition write/root/module insertion/watchdog open/sysfs write/reboot/Fastboot action was done. Stock restore remains untested.

**Next offline actions:** compare exact `.640` thermal module binaries and DT sensor-zone indices with available source; determine safe sensor freshness contract; identify/decode the vendor policy parser without assuming units; audit `.640` watchdog source/handoff and recovery path. Keep the candidate unapproved until safety and recovery evidence is adequate. See `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md`.

### Thermal-source follow-up — 10 December 2026, 08:32 IST

- Extended EROFS snapshot v2 inventories 278 exact `.640` thermal/init/charging/VINTF/SELinux records; 271 text files are preserved under `05_SELinux_and_Vendor_Init/erofs_snapshot_20261210_v2`.
- `thermal_core` is an Android 31 AArch64 PIE and statically references Android properties, MIPC, thermal HAL socket, `/vendor/etc/thermal/thermal.conf`, and Android thermal sysfs. The vendor config is encoded. ODM thermal integers have unspecified units/domain; `fastchg/21862` declares project 21642. Do not promote them to AURA limits.
- Available OnePlus source is CPH2411 `.500`; LVTS performs register reads per get_temp callback and watchdog probe may write/ping a running watchdog in that version. This is not exact `.640` source evidence. Keep thermal limits disabled and the watchdog backend unopened.
- Full source/hashes: `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`; snapshot log SHA-256 `1dce53c325bacd8b6b1a61e059a750128632c0f9d368dd9d0ba692b769e31960`.

## Current resume point — Phase 28A.1.2 — 10 December 2026, 09:47 IST

**Do not repeat the completed baseline scan or re-run the accepted Phase 12/v0.4 builds.** The current phone snapshot is direct read-only ADB only: CPH2411 / OP5566L1 / MT6895, OOS14 `.640`, slot `_b`, unlocked/orange, verity enforcing, SELinux Enforcing, battery 100% / 22.1 C / USB-powered. Evidence: `../logs/AURA_Phase28A1_LiveBaselineReadOnly_20261210T041046Z.txt` SHA-256 `9457d79710c37289dc68e5b20f7f2324dc1f5fc2d92a89a5f45812b3f6db2aad`.

The exact `.640` kernel callback path is verified offline. `temp_show` at `ffffffc00908f0b0` calls `thermal_zone_get_temp`; the latter dispatches through `tz->ops->get_temp`. Three 64-byte function prologues match exactly once in the original raw kernel `Image`. Symbolized ELF is at `03_Thermal_and_Power/analysis_artifacts/AURA_CPH2411_OOS14_640_symbolized_kernel.elf` (SHA-256 `26f189b8f03d824cae8cfc8344c484acc022b87489f33d3e48427293bda0e599`). Read `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md` for the evidence and disassembly logs.

Exact `.640` `board_temp.ko` has a 25,000 mC branch when its prior-value field is zero. This may represent initialization/fallback behavior; its field semantics and active zone mapping are unresolved. Do not configure a production AURA sensor policy from this value or from ThermalHAL severity thresholds. Thermal policy remains disabled, watchdog remains unopened, and candidate remains offline-only.

The independent app/service prototypes are in `13_AURA_AI_Core`, `15_Developer_Agent`, `16_AURA_Trade`, `17_AURA_HackLab`, `18_AURA_Guardian`; tests are in `20_Testing_and_Validation/test_phase28a1_subsystems.py`. Final host suite is **19/19 PASS**, log `../logs/AURA_Phase28A1_SubsystemPrototypeTests_20261210T042808Z.txt`, SHA-256 `f83bedf8e4d31905ee43b4c82dedb9280939113cf62045cf8dda2aa3c9e669e9`. Trade/HackLab are distinct prototype packages with CLI desktop-entry stubs and icons, not mobile GUIs. No real network probe, market feed or order occurred.

### Exact next engineering actions

1. Continue offline against the extracted `.640` DTB/DTBO and exact thermal modules: derive actual thermal-zone type/name to provider/compatible mapping; do not infer mapping from module presence alone.
2. Trace the `board_temp` zero-prior-value field and ADC table to determine when the 25 C branch executes; treat fallback as invalid for safety until proven fresh.
3. Continue targeted disassembly of the exact `.640` `thermal_core`/`thermal_intf` policy decode path; establish config units and provider call behavior. Do not execute the Android daemon under host Linux.
4. Separately audit `.640` watchdog binary behavior, LK handoff, timeout ownership and non-destructive abort/recovery. Do not open or ping `/dev/watchdog`.
5. Turn only verified facts into a guarded offline policy, extend QEMU fault tests, and revalidate restore artifacts. Keep physical boot **NO-GO** while any safety or recovery gate remains open.

Phase 12 hash remains `2d05500a851cb6674a4103f69d21421560a56fabd28ebdc81ebc1977d88d15bc`; exact stock boot and unapproved v0.4 hashes were rechecked unchanged. Kernel source checkout remains clean. No physical operation occurred. A saved PowerShell read-only preflight script could not run under the host execution policy; the policy was left unchanged, and direct `adb.exe` commands were used instead.



## Latest continuation checkpoint - Phase 28A.1.3 - 10 December 2026, 10:24 IST

- Current phone baseline was re-read using direct read-only ADB. Device: CPH2411 / OP5566L1 / `ossi`, project 21862, MT6895; OOS14 `.640`, Android 14, kernel 5.10.198, slot `_b`, unlocked/orange, dm-verity enforcing, SELinux Enforcing. Battery full/100%, USB-powered, 22.7 C. Raw log: `../logs/AURA_Phase28A1_LiveDeviceReadOnly_20261210T044232Z.txt`, SHA-256 `5be84b0335c4fd8008bdd340f9e264ef8031929e34953a965ff3ff4d0acd6557`.
- ThermalHAL status is 0; current HAL values are in that log. Shell cannot read raw thermal-zone/cooling state. It sees 51 thermal-zone and 11 cooling-device directories. UDC/role switches exist; ConfigFS gadget is absent; Type-C and pstore listings are denied; pmsg0 is write-only. USB/pstore log: `../logs/AURA_Phase28A1_UsbAndPstoreReadOnly_20261210T045244Z.txt`, SHA-256 `dcf1bfd43c5eb0e039e08cb1ff1609540c05c4de112363451fa393dbd18443f0`.
- New reference: MT6895-Mainline qqcandy 6.18 tree. Its board projects 21143/22801 differ from the phone's 21862. It uses an embedded initramfs and forces `/xinit`; its docs say external Android header-v4 ramdisk acceptance is unverified. Treat as shared-SoC reference only.
- Windows Python 3.13.5 tests passed 98/98 and 19/19. Logs: `../logs/AURA_Phase28A1_MasterMission_TestSuite_Windows_20261210T045500Z.txt` SHA-256 `42e3681846365b2ea3f31ca505c8ab878da715f98bce0ae808dd2aa1ef32b4b2`; `../logs/AURA_Phase28A1_SubsystemPrototypeTests_Windows_20261210T045700Z.txt` SHA-256 `a5129e48f8d5c7020708dca397ca74163844f9a944a3a673d1d056a206fb6b31`.
- Phase 12, exact `.640` stock boot and retained unapproved candidate hashes still match. Source/asset manifest has 28 files and SHA-256 `e3bb810c7a0c5ffd8ac7b7aae0299e40b57b39dfaf3028701fea221742e1b047`.
- Direct WSL execution returns `Wsl/E_ACCESSDENIED`; no host settings were changed. The new runner `../scripts/AURA_Phase28A1_ResumeEngineering.sh` passes `bash -n` but has not run under Debian.

**Next action in the existing Debian terminal:** `bash /mnt/c/AURA/scripts/AURA_Phase28A1_ResumeEngineering.sh --full`. It runs offline EROFS checks, host tests, native C/AArch64 build, initramfs and generic QEMU acceptance, then creates a new unapproved offline candidate. It contains no phone or partition commands. Afterward, start a project-21862 DT port using exact CPH2411 `.640` DTB/DTBO evidence; do not transplant qqcandy board data. Physical boot remains **NO-GO**.

- Latest read-only candidate structure log: `../logs/AURA_Phase28A1_CandidateStructureReadOnly_20261210T050937Z.txt`, SHA-256 `87ad4832eaa3a1d28c0dd147c28b74bb7405b13d85bd1e374b6da1ae4fe77ba6`. It confirms v4 layout, exact stock kernel bytes, legacy LZ4 ramdisk, unsigned status, and size/alignment limits. It does not prove bootloader acceptance. Preserve the candidate and keep physical boot **NO-GO**.


## Phase 28A.1.4 exact resume point - 10 December 2026, 10:59 IST

The user ran AURA_Phase28A1_ResumeEngineering.sh --full in Debian. Overall PASS. Full log: ../logs/AURA_Phase28A1_ResumeEngineering_20261210T052610Z.txt, SHA-256 4731a97e918d2a423d416b846eb065c3e3e411970062d93bd30cfd1ba7f372fd. EROFS index/snapshot and vendor init dependency report are current. Tests passed: 63 master Python, 19 AURA subsystem, 18/18 host C, 18/18 ARM64 C under qemu-user, 5/5 generic ARM64 QEMU PID1. New reproducible boot-v4 candidate hash is aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0; unsigned and unapproved.

Production initramfs and compiled executables are now published under ../phase28a1-delivery/v04-prototype/artifacts/v0.4-native-build-20261210T052840Z. All 12 checksum entries passed; SHA256SUMS SHA-256 93598391cea55a3b669a2176200bfab69f35ccfa1f634347a5027b726cd222fd. Publisher log: ../logs/AURA_Phase28A1_PublishV04Artifacts_20261210T055052Z.txt, SHA-256 2423e4c5774324bb3c112dcca5744fcb30aa16337f03828b479daccb6abac9c0. No further copy action is needed.

Next: continue exact project-21862 DTB/DTBO and .640 EROFS module/firmware/SELinux mapping; close the board-specific thermal, watchdog/abort, boot-ramdisk and stock-restoration gates. Physical boot stays **NO-GO**.


## Phase 4 / 28A.3 exact resume point — 10 December 2026, 11:50 IST

- Phase 4 read-only ADB revalidated CPH2411 / OP5566L1 / project 21862 / MT6895, OOS14 `.640`, Android 14, kernel 5.10.198, slot `_b`, unlocked/orange, verity enforcing and SELinux Enforcing. Raw log `../../logs/AURA_Phase4_LiveReadOnly_20261210T060445Z.txt`, SHA-256 `fb340bb9c2190709e2593249ea02ed3180e01593f4ed7233caf9aeda126d6c3c`.
- New live inventory: 51 thermal zones / 11 cooling devices; battery Full at 100% and 24 C, USB online. `mtk_wdt` is loaded/bound but watchdog state/timeout attributes are absent; its root-only node stayed unopened. Raw thermal zone, Type-C, and pstore reads remain denied.
- Exact DT properties report DTB/DTBO 0/0 and entry 0 matches project 21862. Final FDT fixups/panel unknown.
- Read-only vendor init inspection confirms Android service/property dependencies, `mount_all`, and `tune2fs` on userdata. Vendor thermal configs are obfuscated; the existing exact `.640` thermal daemon/disassembly analysis in `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md` remains the reference. No thresholds enabled.
- Current code acceptance: 63 v0.4 Python tests, 12/12 native artifact hashes, candidate structure/hash PASS. Prior 18/18 host C, 18/18 AArch64 C and 5/5 generic QEMU tests remain valid offline evidence. Candidate SHA-256 `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`, unsigned/unapproved.
- All 18 Phase 4 required documents are under `25_Phase4_Physical_Hardware_Validation/`. Master report: `25_Phase4_Physical_Hardware_Validation/00_Master_Control/AURA_PHASE4_MASTER_EXECUTION_REPORT.md`; G01-G20 matrix and final decision are in `12_Acceptance_Tests/` and `14_Final_Consolidated_Report/`.
- `25_Phase4_Physical_Hardware_Validation/00_Master_Control/PHASE4_SHA256SUMS.txt` covers 28 reports, selected evidence, verifier source and raw logs; SHA-256 `d062ae0485ce46a80b9f13538ac8dbcfc1c3fcc48fc404f2cad4385480bfd09d`; 28/28 entries rechecked.
- **Physical boot remains NO-GO.** No reboot, boot, flash, root, watchdog open, module insertion, hardware control, or partition operation occurred.

Next work: continue offline exact `.640` thermal decoder and provider/DT-zone mapping, watchdog/thermal abort source analysis, native init/SELinux/USB contract, and exact CPH2411 restoration evidence. Do not repeat completed broad EROFS inventories or rebuild the already-published v0.4 unless source changes. Re-score G06–G17 before any separate physical-action phase.

## Phase 4B active continuation pointer — 10 December 2026

Continue in `research files2/00_Master_Control/RESUME_STATE.md`; use `research files2/context.md` for the current baseline. Read-only ADB has since confirmed normal Android return on CPH2411 OOS14 `.640` / slot `_b`; Recovery UI entry remains unobserved, so the transition is partial. See `research files2/00_Master_Control/RESUME_STATE.md` for latest labelled thermal evidence and continuation. Native boot remains NO-GO. Keep original source, firmware and v0.4 artifacts untouched.