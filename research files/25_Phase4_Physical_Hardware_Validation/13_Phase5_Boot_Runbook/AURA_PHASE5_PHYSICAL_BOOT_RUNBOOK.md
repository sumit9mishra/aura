# AURA Phase 5 — Conditional Physical Boot Runbook

**Status:** Preparation only; not executable today. A Phase 4 **GO** and a separate review of the exact planned device operation are required. The v0.4 candidate is unapproved.

## Gate 0 — Do not proceed until closed

Require all of the following: (1) CPH2411 `.640` identity and candidate hashes revalidated; (2) native thermal types/units/freshness and conservative board limits reviewed; (3) stock thermal shutdown path and an independent abort are verified; (4) watchdog handoff/timeout/close semantics are known or the experiment is redesigned not to depend on it; (5) exact OnePlus boot/vendor-ramdisk and SELinux behavior is defensible; (6) native diagnostic link works in an offline target-kernel test and does not defeat the battery guard; (7) exact-model stock restoration/service route and complete artifacts are independently reviewed; (8) written go/no-go review names the single candidate and single target slot. These gates are currently open.

## Gate 1 — Read-only preflight (only after Gate 0)

Reconfirm model/product/project, OOS build, kernel, slot, unlocked/orange state, SELinux, battery and temperature. Hash the exact boot candidate and stock recovery set. Confirm free battery/thermal margin under a validated policy and ensure a human is present with a cable and known host access. Record a sanitized baseline without serial/IMEI. If any field differs, stop.

## Gate 2 — Boot method selection

The exact-device record says standard `fastboot boot` returned `remote: unknown command`; do not assume RAM boot. A persistent boot-slot write would therefore be the likely route, but Phase 4 has not approved or prepared it. Do not choose a slot or write command until the exact partition map, image acceptance and restore route are reviewed. Never use the inactive slot as presumed backup. Keep `vendor_boot`, DTBO, vbmeta, LK, preloader, modem and identity/calibration partitions unchanged.

## Gate 3 — Controlled observation plan (future only)

If a separately reviewed experiment is authorized, use one attempt only with a predeclared short observation window, continuous validated temperature/battery telemetry, visible physical access and a tested diagnostic host. First observable criterion is AURA PID 1 logging a positive board/DT identity and fresh-sensor check, then a bounded receive-only USB diagnostic link. Do not enable a shell, mount Android userdata, start apps, load unverified modules, enable AI, or alter charging/thermal controls. If telemetry or USB disappears, a threshold trips, or identity is unexpected, invoke the validated abort once and stop. No repeated image/slot attempts.

## Current stop point

The v0.4 production image is fail-closed, has no validated thermal sensors, no physical watchdog backend and no shutdown action. No documented temporary boot path is available. The restoration rehearsal and native diagnostic channel are incomplete. **Do not perform Gate 1–3 on the device today.** Continue offline work on thermal-policy decoding and recovery proof; return for a new review only when G06–G17 are closed.
