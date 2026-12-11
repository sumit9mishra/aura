# AURA Phase 4 — Complete Acceptance Matrix

| Gate | Requirement / validation | Actual result and evidence | Uncertainty / next action | Status |
|---|---|---|---|---|
| G01 | Exact device identity | CPH2411, OP5566L1, `k6895v1_64`, project 21862, MT6895 via read-only ADB | Recheck before any later physical action | PASS |
| G02 | Firmware/kernel identity | OOS14 `.640`, Android 14, kernel 5.10.198…, `_b` | Snapshot only; OTA may change | PASS |
| G03 | Boot target/capacity | v4 candidate 21,278,720 B; below historical 64 MiB boot-slot reference | No fresh capacity read; no write | PARTIAL |
| G04 | Exact DT/overlay | reported indices 0/0; entry 0 supports project 21862 | Final FDT, LK fixups and panel variant unknown | PARTIAL |
| G05 | Boot image composition | Candidate structural layout/hash passes; stock vendor_boot retained separately | OnePlus ramdisk concatenation/precedence and PID 1 launch untested | PARTIAL |
| G06 | Board thermal sensors accessible | 51 zones counted; Android shell denied raw `type`/`temp` | Native root mapping/freshness missing | BLOCKED |
| G07 | Defensible thermal policy | vendor conf obfuscated; HAL/cache disagree; production limits disabled | Derive exact raw units, limits and fault behavior | BLOCKED |
| G08 | Independent thermal protection | static emergency trip/module chain mapped | Native trip registration, governor and poweroff untested | BLOCKED |
| G09 | Battery/charging protection | 100%, Full, 24 °C, USB-online; guard checks battery/power | No native telemetry test; current state is intentionally rejected by v0.4 | PARTIAL |
| G10 | Hardware watchdog ready | `mtk_wdt` loaded/bound; root-only node; sysfs attributes absent | Timeout, running state, close and LK handoff unknown | PARTIAL |
| G11 | Independent abort | no AURA abort/poweroff; button shutdown only helps responsive phone | Need independent tested abort and recoverability | BLOCKED |
| G12 | Vendor init compatible | live RCs inspected; contain Android imports, mounts, userdata `tune2fs`, sysfs writes | No safe minimal subset implemented | BLOCKED |
| G13 | SELinux compatible | Android Enforcing; vendor CIL/context files exist | No AURA policy/init integration test | BLOCKED |
| G14 | Protected ARM64 PID 1 | ARM64 code and generic QEMU cases pass; production policy safe-halts | No target hardware, SELinux or driver handoff | PARTIAL |
| G15 | Native diagnostics | Android ADB works; UDCs/roles identified | No native USB/configfs/serial channel demonstrated | PARTIAL |
| G16 | Stock artifacts verified | exact OTA boot/vendor_boot/DTBO/AVB hashes recorded and retained | Restore not rehearsed; incomplete recovery set | PARTIAL |
| G17 | Device-specific recovery | prior Fastboot return known; `fastboot boot` reported unknown command | failed-boot restore and service recovery unverified | BLOCKED |
| G18 | Reproducible candidate integrity | candidate SHA/header/components verified; 12/12 build manifest passes | This is offline only | PASS |
| G19 | Compiled-code acceptance | 63 Python, 18 host C, 18 AArch64 C and 5 generic QEMU tests pass | No MT6895 hardware acceptance | PASS |
| G20 | Physical boot readiness | required thermal, abort, SELinux, USB and recovery gates open | Do not boot/flash | BLOCKED |

**Decision rule:** G20 is BLOCKED while any critical thermal, independent abort or credible recovery gate is open. QEMU and documentation cannot pass physical gates.
