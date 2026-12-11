# AURA Physical Boot Readiness

**Decision:** **NO-GO** for AURA physical boot or partition write at this checkpoint.

## Last observed phone state

### Fresh Phase 28A.1.1 refresh — supersedes the older values above

Read-only ADB on 10 December 2026 observed CPH2411 / project 21862 / MT6895, `CPH2411_14.0.0.640(EX01)`, Android 14, kernel `5.10.198-android12-9-o-gde711a41f199`, slot `_b`, unlocked bootloader, Verified Boot `orange`, dm-verity `enforcing`, SELinux `Enforcing`, and DTB/DTBO index 0. Battery reported 100%/full at 23.4 °C with USB power. Serial and IMEI were omitted. Sanitized log: `../logs/AURA_Phase28A1_ReadOnlyRefresh_20261210.txt`, SHA-256 `B7D6D5783CD9B52246652F36291C28D7C18B7EE3EA74AB03F3B73ECD8D72C85E`; details in [Phase 28A.1.1](AURA_PHASE28A1_1_LIVE_REFRESH_AND_SUPERVISOR.md).

Read-only ADB in Phase 28A.1 last observed OnePlus 10R CPH2411 / MT6895, OOS14 `CPH2411_14.0.0.640(EX01)`, Android 14, active slot `_b`, bootloader unlocked, Verified Boot orange, SELinux enforcing, battery 100%/full at 25.3 °C. No physical interaction occurred in the current mission. See the corrected redacted log `../logs/AURA_Phase28A1_ReadOnlyEvidence_Corrected_20261210_030917.txt`.

## Gates

| Gate | State | Evidence still needed |
|---|---|---|
| Device/partition identity | PARTIAL | Reconfirm live before any later controlled operation; keep current slot/partition map. |
| Exact stock firmware/recovery artifacts | PARTIAL | Retained and hash-checked in prior phases; a stock-boot_b restore and hard-brick recovery have not been rehearsed. |
| Temporary boot/abort route | BLOCKED | Standard `fastboot boot` returned `remote: unknown command`; independent abort path unproven. |
| DTB/DTBO selection | PARTIAL PASS | Index 0 reported and artifact hash/entry matched; final LK FDT modifications and panel remain unverified. |
| Thermal/battery protection | BLOCKED | Exact selected-DT provider/module and cross-partition CRC/load dependency mapping is complete; Android HAL readings/severity thresholds were observed. Raw native sample freshness, AURA limits, throttling and poweroff remain unvalidated. |
| Watchdog | BLOCKED | Exact `.640` `mtk_wdt.ko` is present in vendor_boot, 29/29 imported CRCs match, and live read-only ADB confirms it is loaded and bound to `1c007000.watchdog`; state, timeout, LK handoff, ping and close/failure semantics remain unknown. |
| Init/SELinux/vendor ramdisk | BLOCKED | PID 1 handoff, policy, module loading and required vendor init services untested. |
| Native diagnostics | BLOCKED | Android USB works, native gadget/controller state has not been demonstrated. |
| Protected v0.4 startup | BLOCKED | Host guard plus bounded supervisor and sparse/partition inventory regressions pass 98 combined tests; no ARM64 PID 1/initramfs, production action backend or QEMU fault suite exists. |
| Reproducible candidate | BLOCKED | No v0.4 artifact exists. |

No GO decision follows from passing host tests. The earliest next milestone is a compiled, reproducible v0.4 PID 1/initramfs tested in QEMU with fault injection, plus source-derived board thermal/watchdog policy and a credible restore rehearsal plan. The fresh Android HAL values do not change the gate: its severity thresholds are not raw Linux policy, and the watchdog node remains unopened. A later controlled physical attempt requires an applicable execution phase after the technical gates; this mission forbids persistent boot writes.

## Current gate update — 10 December 2026, Phase 28A.1

| Gate | Current status | Evidence |
|---|---|---|
| Exact device/baseline | PASS, read-only | Latest CPH2411 `.640`, slot `_b`, unlocked/orange; serial-redacted ADB log. |
| Exact stock artifacts | PASS, host-side | `.640` boot/vendor_boot/DTBO/vbmeta manifest hashes verified; stock boot equals 64 MiB reported partition capacity. |
| Protected ARM64 PID 1 | PARTIAL | Static AArch64 binary, fail-closed path, 18/18 host + 18/18 ARM64 tests, 5/5 generic QEMU cases. Production policy disabled and safe-halts. |
| Candidate package | PARTIAL | v4 structure, stock kernel identity, deterministic pack, aligned and under partition limit; signature 0, no AVB acceptance. |
| Board thermal policy | BLOCKED | Encoded `.640` thermal configs; ODM threshold units/domain absent; available `.500` source is not exact `.640`; no safe limits or AURA module-load proof. |
| Watchdog/abort | BLOCKED | `.500` driver source shows hardware-affecting probe behavior; exact `.640` timeout/LK handoff and independent abort remain unknown. Backend unopened/disabled. |
| SELinux/vendor init | PARTIAL | Exact init/SELinux files inventoried; Android init contains userdata tune2fs, and Android precompiled policy/service/property context is not integrated into AURA. |
| Native USB | PARTIAL | Exact Android configfs/UDC actions mapped; no AURA gadget setup or physical diagnostic path validated. |
| Restore after failure | BLOCKED | Stock artifacts and partition sizes known; no write/restore rehearsal or hard-brick method proven. |

**Decision: NO-GO.** Do not boot or flash the v0.4 candidate. The generic QEMU result is not hardware validation, and the candidate intentionally safe-halts with the current disabled thermal policy. Detailed evidence is in `24_Final_Consolidated_Report/AURA_HEAVY_ENGINEERING_EXECUTION_RESULTS.md`.

## Phase 28A.1.2 current evidence — 10 December 2026

Latest direct read-only ADB confirms the expected CPH2411 / OOS14 `.640` / slot `_b` state, bootloader unlocked with Verified Boot orange, verity enforcing and SELinux Enforcing. Battery is 100% and USB-powered. Sanitized capture: `logs/AURA_Phase28A1_LiveBaselineReadOnly_20261210T041046Z.txt`, SHA-256 `9457d79710c37289dc68e5b20f7f2324dc1f5fc2d92a89a5f45812b3f6db2aad`.

Exact `.640` raw-kernel disassembly now verifies that `temp_show` synchronously invokes the thermal-zone provider callback for each sysfs read. Provider-level freshness remains unknown; `board_temp.ko` has a 25 C return branch when its prior-value field is zero, and active zone/provider/DT wiring is not mapped. Android ThermalHAL values and severity thresholds do not close this gate. Keep production thresholds disabled.

**Readiness is unchanged: NO-GO.** Watchdog/LK handoff, independent abort, SELinux/vendor-init transition, native USB diagnostics and stock restore remain unverified. The v0.4 image remains unsigned and unapproved. No physical boot, flash, root, reboot, module insertion, watchdog open, sysfs/hardware write, or partition operation occurred.



## Phase 28A.1.3 live readiness update - 10 December 2026

**Decision: NO-GO unchanged.** Current read-only baseline identifies project 21862 / `ossi`, CPH2411, MT6895, OOS14 `.640`, `_b`, unlocked/orange, verity enforcing and SELinux Enforcing. ThermalHAL works but ADB cannot read raw thermal zone or cooling state attributes. UDC/role switch nodes exist; ConfigFS gadget is absent. pstore/Type-C listings are permission denied and `/dev/pmsg0` is write-only to the shell.

A public MT6895 mainline peer port uses board projects 21143/22801 and a built-in `/xinit`; it does not validate the CPH2411 DT or the v0.4 external ramdisk route. Physical boot requires a project-21862 tree, validated thermal contract, watchdog/independent abort, init/SELinux decision, diagnostic channel and stock restoration evidence. Current evidence, including exact log hashes, is in the heavy engineering results report.
## Phase 4 physical gate refresh — 10 December 2026

The new read-only snapshot confirms CPH2411 project 21862 on OOS14 .640, slot _b; the device is unlocked/orange, SELinux Enforcing. DTB/DTBO selection is 0/0 and entry 0 matches project 21862. This does not resolve final FDT fixups or boot ramdisk precedence.

| Gate | Latest status | Phase 4 evidence |
|---|---|---|
| Device and firmware identity | PASS at snapshot | Sanitized read-only ADB capture |
| Project DT/DTBO | PARTIAL | Index 0/0 and project-compatible entry 0; final tree/panel unknown |
| Candidate format/integrity | PASS offline | v4 layout, exact stock kernel and ramdisk hashes, 0 signature-size, 12/12 artifact checks |
| Thermal sensor/policy | BLOCKED | 51 zones listed; raw sensor reads denied; encoded config and unspecified ODM units; production guard disabled |
| Battery/power | PARTIAL | Full/100%, 24 °C, USB-online; guard correctly refuses current state |
| Watchdog/abort | BLOCKED | Driver loaded/bound; state/timeout unavailable; no independent abort |
| Vendor init/SELinux | BLOCKED | Android RC has Android service dependencies and userdata tune2fs; no AURA policy/handoff |
| Native diagnostics | PARTIAL | Android ADB/UDCs visible; native USB gadget untested |
| Recovery | BLOCKED | OTA artifacts retained; no restore rehearsal, complete service kit, or confirmed temporary boot |
| Offline code/tests | PASS | 63 Python, 18 host C, 18 AArch64 C, 5 QEMU PID1 cases; hardware behavior untested |

NO-GO remains. See the Phase 4 acceptance matrix and final decision in 25_Phase4_Physical_Hardware_Validation/.
