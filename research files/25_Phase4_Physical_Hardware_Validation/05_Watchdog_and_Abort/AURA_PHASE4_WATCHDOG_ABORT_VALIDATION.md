# AURA Phase 4 — Watchdog and Abort Validation

## Exact-device facts

- `/proc/modules` shows `mtk_wdt`; retained `.640` analysis identifies its DT node as `/soc/watchdog@1c007000`, compatible `mediatek,mt6895-wdt`, and its Android platform device as `1c007000.watchdog`.
- `/dev/watchdog` and `/dev/watchdog0` exist as root-only character devices. The Android shell sees the class symlink, but `identity`, `state`, `timeout`, `bootstatus` and `nowayout` attributes are absent (consistent with the retained config's `CONFIG_WATCHDOG_SYSFS` unset).
- The driver was not opened, armed, pinged, stopped or otherwise controlled. The LK-running state, effective timeout, pretimeout/reset behavior and ownership across PID 1 handoff remain unknown.
- The stock configuration has `CONFIG_WATCHDOG_HANDLE_BOOT_ENABLED=y`; generic watchdog-core behavior is conditional on the exact driver registering a running watchdog correctly. This is not evidence of the runtime handoff on CPH2411.

## AURA status and abort limits

The compiled v0.4 production build leaves physical watchdog open disabled (`AURA_WATCHDOG_PHYSICAL_ENABLED=0`). If reached, that path returns refusal; current production thermal policy fails earlier. No production shutdown backend is enabled. The generic QEMU mock watchdog is test-only.

No guaranteed independent abort exists if the CPU is wedged before USB diagnostics become available. Android's documented forced power-off key combination is a user-level escape for a responsive handset, not a hard-brick recovery method. Do not treat it as a substitute for a proven bootloader/service recovery path.

**Result:** G10 PARTIAL; G11 BLOCKED. Keep `/dev/watchdog0` unopened until the exact driver, current running state, timeout, close semantics and tested heartbeat/abort contract are available. Do not perform register writes.

Evidence: `../../../logs/AURA_Phase4_LiveReadOnly_20261210T060445Z.txt`; `../../../logs/AURA_Phase4_WatchdogInitSELinuxReadOnly_20261210T061810Z.txt`; `../../../logs/AURA_Phase28A1_Watchdog_Module_Validation_20261210.txt`. Reference: [Linux watchdog API](https://docs.kernel.org/watchdog/watchdog-api.html).
