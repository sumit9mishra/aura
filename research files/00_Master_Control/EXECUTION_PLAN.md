# AURA Execution Plan — Dependency Order

**Checkpoint:** 10 December 2026. This is a live engineering queue, not a claim that later stages passed.

```text
Preserved .640 artifacts + accessible build host
                   |
                   v
Exact source/ramdisk/DTB provenance + thermal/watchdog policy
                   |
                   v
Protected PID 1 + fail-closed guard + SELinux/vendor-init plan
                   |
                   v
Reproducible v0.4 initramfs/boot image + mocks + QEMU fault tests
                   |
                   v
Recovery preflight + independent abort + restore path evidence
                   |
                   v
Physical boot readiness review (currently NO-GO)
                   |
                   v
Later separately authorized physical trial -> UI/hardware -> AURA services
```

## Immediate order

1. Keep stock phone and all retained images/source immutable; do not repair the incomplete vendor checkout.
2. Resolve a supported Linux build environment without bypassing WSL/host controls. Until then, develop and test host-side reference code.
3. Extract exact `.640` vendor thermal policy, init, SELinux and module dependency evidence from retained firmware/source.
4. Determine which sensor paths update on each read and derive conservative limits from exact vendor policy; do not use the 116.5 °C critical trip as a target.
5. Inspect the exact watchdog implementation and boot-enabled ownership; never open `/dev/watchdog0` until semantics are understood.
6. Port the guard into a protected PID 1, remove the v0.3 root shell/retry behavior, and implement bounded failure handling.
7. Build twice and compare deterministic CPIO/boot artifacts; run missing/hot/stale sensor, watchdog, startup timeout, child crash and shutdown fault tests in QEMU.
8. Reconcile the recovery runbook and physical readiness gates. This mission does not authorize persistent boot writes.
9. After a later physical boot, proceed to native USB, thermal/battery, display/touch and then other hardware.
10. Keep AI/Trade/HackLab services behind independent permission gateways and separate app/data stores; defer heavy integration until base OS stability.

The tracker and decisions are `TASK_TRACKER.md` and `DECISION_REGISTER.md`; exact resume state is `RESUME_STATE.md`.
