# AURA v0.4 Implementation Report

**Updated:** 10 December 2026  
**Status:** Guard reference core implemented and host-tested; protected initramfs/PID 1 **not complete**.

## Code delivered

- Source: [`phase28a1-delivery/v04-prototype/aura_v04_guard.py`](phase28a1-delivery/v04-prototype/aura_v04_guard.py).
- Tests: [`phase28a1-delivery/v04-prototype/test_aura_v04_guard.py`](phase28a1-delivery/v04-prototype/test_aura_v04_guard.py).
- Acceptance log: [`../logs/AURA_Phase28A1_v04Guard_Tests_20261210.txt`](../logs/AURA_Phase28A1_v04Guard_Tests_20261210.txt), SHA-256 `edb0a2390b79af7c50216a84940881c4a60143969aa2b7bcbab51b542f331a23`.

The code validates an explicit CPH2411/DTB0/DTBO0 policy, requires independent CPU/GPU/battery/skin/SoC-max inputs, reads a registered `soc_max` critical trip, checks range and policy limits, rejects stale snapshots and unsafe battery/power states, prevents paths escaping a supplied sysfs root, and returns one fail-closed decision. Its monitor loop accepts an injected sample provider and abort callback for deterministic tests.

## Tests actually run

**33/33 tests passed** under Windows Python 3.13.5 in 0.695 seconds. Coverage includes valid/invalid policies, unsupported model/indices/hash, path traversal and aliases, absent/bad/hot/stale/future sensor data, missing SoC critical trip, invalid battery/power state, monitor cadence and one-shot failure callback.

Source SHA-256: `35fca12c9e04407f5465aad487ad118b5fcb8341740364ffdf119e647e2b8991`. Test-source SHA-256: `73b6720baaebb9b6f2c22ae2bab858d4b6fe40850ca636dd58da3bb6c370c1e6`.

These are host tests over temporary fake sysfs trees. The temperature and battery values in fixtures are synthetic. The tests do not validate the physical sensor driver, stale hardware sampling, thermal throttling, watchdog, shutdown, SELinux, PID 1, QEMU, ARM64 compilation or handset behavior.

## Phase 28A.1.1 supervisor and fresh-device update

Added `phase28a1-delivery/v04-prototype/aura_v04_supervisor.py`. Its 18 new tests cover bounded startup, service restart budget, required/optional failure, guard exceptions, no-console fallback, direct shell executable rejection, termination escalation, shutdown action injection and refusal by the default action backend. The service launcher and safety actions are injected test doubles; the prototype starts no real process and performs no shutdown, reboot, watchdog, sysfs or partition operation.

The deterministic combined run passes **84/84 tests** (21 Phase 28A.1 + 63 v0.4). Log: `../logs/AURA_Phase28A1_MasterMission_TestSuite_20261210.txt`, SHA-256 `18AF948E6E349940FD50244A5A84D0D5DE76341D7E203942A0F4DCF9027C350D`. Source/test hashes and limitations are in `AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md`.

Fresh read-only ADB revalidated the exact `.640` baseline, `_b`, unlocked/orange, SELinux enforcing and DTB/DTBO 0. Android reported 51 zones, 11 cooling devices, HAL status 0 and the current/cached readings and severity thresholds listed in the phase report. AOSP's threshold contract means those HAL outputs cannot be treated as raw native limits. Sanitized evidence: `../logs/AURA_Phase28A1_ReadOnlyRefresh_20261210.txt`, SHA-256 `B7D6D5783CD9B52246652F36291C28D7C18B7EE3EA74AB03F3B73ECD8D72C85E`.

The exact entry-00 thermal module mapping now resolves the `oplusboot` → `buildvariant` → `oplus_project` → LVTS cross-partition dependency. It does not prove module probe or thermal behavior. **The supervisor is not a production PID 1 or initramfs; physical boot remains NO-GO.**

## Not yet implemented

- No v0.4 initramfs archive or boot image was built.
- No Linux PID 1 is integrated. Bounded child-supervision behavior exists only in the new host control-plane prototype; no production launcher, action backend, resource enforcement or watchdog handoff exists.
- No production thermal policy or numerical temperature limit was created. `116500 m°C` remains a static SoC emergency trip, never an AURA operating target.
- No modules are loaded and no USB gadget is activated.
- No partition, Android data or hardware control is touched.

This host-side core is an implementation step, not a boot candidate. The physical gate remains NO-GO.

## Build/test environment blocker

The current Windows execution surface has Python and ADB at `C:\platform-tools\adb.exe`; no `clang`, `gcc`, AArch64 cross compiler, QEMU, `mkbootimg` or `dtc` was found on PATH or in the checked project root. Debian WSL still returns `Wsl/E_ACCESSDENIED`; no access control was bypassed. Target builds and QEMU tests remain blocked until a supported Linux/cross-build environment is available.

## Next measurable steps

1. Verify whether the Debian build environment can be made available through its supported UI/session; do not bypass WSL access controls.
2. Port the tested policy/evaluation logic to static AArch64 C while preserving v0.3 unchanged.
3. Add a protected PID 1 that never starts an unrestricted root shell, reaps children, has bounded startup, and uses a separately verified shutdown/abort backend.
4. Derive—not invent—the CPH2411 thresholds, zone mapping, watchdog contract and early-init/SELinux requirements from exact artifacts and read-only device evidence.
5. Build twice, compare archive and boot-image hashes/structure, run mocks and QEMU fault injection, and update the readiness gate. No physical boot/write until every gate is satisfied.

## Phase 28A.1 exact watchdog artifact follow-up

The isolated stock `.640` `mtk_wdt.ko` was extracted from the retained `vendor_boot.img` and independently audited against exact stock-kernel CRC tables: 29/29 imported symbols match and `vermagic` matches the live kernel release. Its CPIO `modules.dep` entry has no dependencies and `modules.load` places it at line 15. A read-only ADB pass confirms the stock module is loaded and bound to the expected `1c007000.watchdog` platform device. This is progress on artifact readiness, not a v0.4 integration: the module has not been copied into an initramfs, loaded on AURA, opened through `/dev/watchdog0`, or handed ownership by PID 1. Running state, effective timeout, LK handoff and reset-controller behavior remain unresolved. Evidence files and hashes are recorded in `AURA_PHASE28A1_ENGINEERING_RESULTS.md`; combined validation is 40/40 host tests.

## Phase 28A.1 native implementation update — 10 December 2026

The C guard now loads its policy with `O_NOFOLLOW`, rejects writable-by-group/other policy files, rejects path traversal and repeated/trailing separators, and resolves sensor/power paths to ensure they stay under the selected sysfs root. New C regressions reject a symlinked policy and a sysfs path symlink escaping that root.

The latest run compiled static AArch64 guard/PID 1/test binaries and passed 18/18 host C tests, 18/18 AArch64 C tests, deterministic production and QEMU initramfs checks, and 5/5 full-system QEMU PID 1 cases. The existing Python suite remains 98/98. Evidence logs: `../logs/AURA_Phase28A1_v04Native_BuildTest_20261210T023530Z.txt`, `../logs/AURA_Phase28A1_QemuPID1_20261210T023530Z/`, and `../logs/AURA_Phase28A1_MasterMission_TestSuite_98_Final_20261210.txt`.

New boot candidate is in `phase28a1-delivery/v04-prototype/artifacts/v0.4-unapproved-20261210T024407Z`. It uses the exact stock kernel, boot header v4 and LZ4 generic ramdisk, but has a disabled thermal policy and therefore safe-halts; there is no Debian rootfs/systemd, no physical watchdog or shutdown backend, no SELinux integration, and no AVB/OEM signature. The artifact is strictly offline and unapproved.

**Status remains PARTIAL; physical boot NO-GO.** Thermal thresholds and `.640` sample semantics are unresolved; watchdog ownership/timeout and independent recovery are unproven. The `.500` source findings are detailed separately in `03_Thermal_and_Power/AURA_CPH2411_OOS14_640_THERMAL_POLICY_AND_SOURCE_ANALYSIS.md`.



## Phase 28A.1.3 boot-path caveat - 10 December 2026

A current community MT6895 Linux project has a qqcandy sibling profile, but it names projects 21143/22801; the live CPH2411 reports project 21862. Its builder embeds a pinned initramfs and forces `/xinit`, and its README calls external Android header-v4 ramdisk delivery unverified. This means the v0.4 stock `.640` boot-v4 package is structurally checked but not proven to launch its replacement ramdisk. Keep the image offline-only and unapproved. Full evidence and references are in `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md`.

## Phase 28A.1.4 Debian execution - 10 December 2026

The full offline run passed: 63 Python master tests, 19 subsystem tests, 18/18 host C tests, 18/18 AArch64 C tests under qemu-user, reproducible production/test initramfs comparisons, and 5/5 generic ARM64 QEMU PID1 cases. Production policy remains disabled and fails closed. A new boot-v4 candidate is reproducible at SHA-256 aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0; it is unsigned/unapproved. Detailed log hashes and limitations are in the consolidated execution report. No physical boot was attempted.


## Phase 28A.1.4 artifact publication

The successful Debian build outputs are delivered under phase28a1-delivery/v04-prototype/artifacts/v0.4-native-build-20261210T052840Z. Raw production CPIO and gzip, production ARM64 guard/PID1, C/ARM64 tests, QEMU-only synthetic archives and SHA256SUMS are included; all 12 checksum entries passed. Publication log: logs/AURA_Phase28A1_PublishV04Artifacts_20261210T055052Z.txt. The boot candidate remains separate, unsigned and unapproved. Physical boot remains NO-GO.
