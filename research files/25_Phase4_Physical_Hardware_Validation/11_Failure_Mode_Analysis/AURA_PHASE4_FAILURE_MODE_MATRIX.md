# AURA Phase 4 — Hardware Failure Mode Matrix

| Failure mode | Evidence / consequence | Existing barrier | Residual risk / required control |
|---|---|---|---|
| Wrong model/build/slot | CPH2411 `.640`, slot `_b` currently observed; future OTA can change inputs | v0.4 identity fields; preflight report | Revalidate live identity and artifact hashes immediately before any later device action |
| Wrong DT/overlay or LK fixup | reported entry 0 matches project 21862; final FDT/panel unresolved | retain stock LK, DTBO and vendor_boot | Need final-tree/active-panel proof or keep UI out of first experiment |
| Kernel/initramfs handoff or ramdisk precedence fails | offline header valid; OnePlus `/init` behavior unknown | v0.4 policy safe-halt | Need exact loader evidence and persistent-boot recovery; no RAM-boot path observed |
| Thermal sensor missing, stale or misidentified | 51 Android zones; raw values denied; current/cached HAL differs | disabled production policy refuses startup | Map raw types/units/freshness, test failure injection and preserve kernel trips |
| Thermal runaway / shutdown unavailable | native poweroff and trip providers untested | stock kernel has emergency trip; not AURA proof | Verify the exact native cooling and poweroff path before enabling services |
| Battery or charging state invalid | Full, USB-online at capture; native paths untested | v0.4 requires adequate capacity, discharging and no external power | Resolve safe diagnostic-link conflict; preserve fail-closed power checks |
| Watchdog armed unexpectedly or ownership lost | driver loaded; state/timeout unavailable; node root-only | physical backend compiled disabled | Verify LK handoff/timeout/close semantics; never trial-open on device |
| PID 1 or child failure | QEMU cases cover selected synthetic exits | no shell; fail-closed safe-halt | Production has no verified independent abort if kernel/CPU stalls |
| SELinux/vendor init conflict | enforcing Android baseline; vendor RCs depend on Android services and write userdata/sysfs | do not import RC wholesale; no permissive override | Build/test minimal policy and init contract offline |
| USB/console unavailable | Android ADB works; native USB untested; no serial fallback | bounded diagnostic design only | Prove receive-only native channel and host visibility before experiment |
| AVB rejects candidate or bootloops | candidate has no OEM authorization and is unapproved | no write/boot in Phase 4 | Exact trust/rollback behavior and restore procedure required |
| Boot failure removes access to Android/Fastboot | stock assets exist but no restore rehearsal/service package | manual force shutdown only for responsive device | Secure credible CPH2411 recovery path; never assume inactive slot is clean |
| Modem/identity/calibration damage | not targeted by candidate; no complete identity backup | no writes to modem/identity/calibration areas | Preserve those partitions and avoid cross-model service firmware |

**Overall:** multiple high-severity scenarios remain uncontained; physical experiment remains NO-GO. This matrix is a planning artifact, not a safety certification.
