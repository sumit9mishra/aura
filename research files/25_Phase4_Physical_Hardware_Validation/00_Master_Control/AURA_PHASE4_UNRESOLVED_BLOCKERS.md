# AURA Phase 4 — Unresolved Blockers

| Priority | Blocker | Evidence | Next measurable resolution |
|---|---|---|---|
| P0 | Raw CPH2411 thermal sensors and safe policy | 51 zones listed; raw Android-shell reads denied; vendor thermal configs are obfuscated; production limits disabled | Obtain exact `.640` policy parser/config source or verified offline extracts; map each native zone and sample update/failure semantics; test without physical heating |
| P0 | Independent abort and thermal poweroff | Stock critical trip exists in static DT/config; native poweroff and AURA abort are untested | Prove kernel critical handling/poweroff path offline from exact source and a safe test backend; do not enable physical watchdog yet |
| P0 | Watchdog handoff | `mtk_wdt` is loaded/bound; state/timeout files absent; root-only node | Analyze exact driver/LK handoff/reset behavior and mock ownership transitions; no device open |
| P0 | Recovery after failed boot | OTA artifacts verified; no restore rehearsal/service package; temporary `fastboot boot` historically unsupported | Obtain exact CPH2411 service-backed restore procedure and a complete verified restore set before any persistent experiment |
| P0 | Kernel/vendor ramdisk handoff | candidate image is structurally valid; no physical proof of ramdisk precedence or `/init` launch | Establish exact `.640` bootloader/vendor_boot behavior from source/artifact and a non-device test; avoid image write |
| P0 | SELinux/init contract | Android Enforcing; vendor RC requires Android properties/services and writes userdata/sysfs | Build a minimal AURA init/security policy offline; validate labels and denials with target kernel config |
| P1 | Native diagnostics | Android UDCs and vendor USB setup identified; native gadget untested | Resolve bounded receive-only diagnostic channel and host procedure; include charging guard interaction |
| P1 | Final DT and active panel/touch | DTB/DTBO indices 0/0 and project compatibility; final FDT/panel unknown | Obtain exact final tree/panel identity without altering overlay selection |
| P1 | Power/charging | live battery readings available but AURA telemetry untested; current USB-online state refuses startup | Design an accepted, fail-closed power condition with an independent observation channel |

Kernel build source remains incomplete; do not reset or repair it. Existing Phase 28A1 Debian build is complete and archived; host Python tests pass. The previous blocker “no target binaries/QEMU” is superseded by the current published v0.4 build and its acceptance evidence. Physical boot remains **NO-GO**.
