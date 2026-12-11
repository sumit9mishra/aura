# AURA Phase 4 — Final Go / No-Go

## Decision: NO-GO for physical native-Linux boot

**The project has made measurable progress, but the OnePlus 10R is not ready for the first AURA boot.** Phase 4 confirms the live exact device/build, project-matched DTBO index, Android sensor inventory, battery and USB state, active stock watchdog driver, live vendor init behavior, candidate structure and software tests. It also found that critical protections and recovery are still unresolved.

## Completed and passed

- Exact CPH2411 / project 21862 / MT6895 / OOS14 `.640` / Android 14 / kernel 5.10.198 identity revalidated. Current bootloader is unlocked and verified boot orange; SELinux remains enforcing.
- Bootloader-reported DTB and DTBO index 0; retained entry 0 matches project 21862.
- v0.4 candidate SHA-256 `aab6c1ac5f47f8ed131161368efdd832555a7338994253a0c7bef3b0de2316d0`; Android boot header v4/layout, stock kernel component and ramdisk hashes verified offline.
- Published build manifest **12/12**, v0.4 Python **63/63**, prior C/AArch64/QEMU suite passed. No acceptance criteria were weakened.
- Live `.640` vendor RC and thermal-policy evidence captured; unsafe `mount_all`/userdata `tune2fs` behavior documented.

## Critical blockers

1. Raw thermal-zone identity/freshness and defensible CPH2411 operating thresholds are unavailable; encoded vendor config is not decoded.
2. No demonstrated AURA shutdown/independent abort or verified MediaTek watchdog ownership/timeout.
3. OnePlus bootloader ramdisk precedence, SELinux startup and native USB channel are untested.
4. The candidate is unsigned/unapproved; v4 parsing does not prove AVB/LK acceptance.
5. Exact stock files are preserved, but no restore rehearsal, complete raw backup or authenticated hard-brick recovery route exists. Temporary `fastboot boot` was historically rejected.

## Safe next action

Continue offline: obtain the exact `.640` thermal parser/config semantics and raw sensor map; validate the native safety contract and USB/power diagnostic design; analyze OnePlus boot/ramdisk and SELinux behavior; and secure a credible CPH2411 restoration path. Recompute G06–G17 and this decision after evidence changes. No phone operation is requested by this report; **no boot, flash, slot change, setting change or watchdog activation is approved here.**

For gate detail see the [complete matrix](../12_Acceptance_Tests/AURA_PHASE4_COMPLETE_ACCEPTANCE_MATRIX.md), [blockers](../00_Master_Control/AURA_PHASE4_UNRESOLVED_BLOCKERS.md), and [conditional Phase 5 runbooks](../13_Phase5_Boot_Runbook/AURA_PHASE5_PHYSICAL_BOOT_RUNBOOK.md) and [restoration runbook](../13_Phase5_Boot_Runbook/AURA_PHASE5_EMERGENCY_RESTORATION_RUNBOOK.md).
