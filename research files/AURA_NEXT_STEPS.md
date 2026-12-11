# Project AURA Roadmap and Next Actions

**Baseline:** CPH2411 on locked OxygenOS 14.0.0.640(EX01), verified 8 December 2026. This plan preserves the locked bootloader and does not authorize partition changes.

## Earliest milestone and current blocker

The earliest useful milestone available now is a fully reconciled, CPH2411-specific offline boot-input inventory plus read-only stock Android hardware validation. This has started. The first code proof would be an isolated kernel/initramfs build after a complete version-matched source/configuration set is assembled and a build is separately approved. A first *device* Linux boot is blocked: no OEM-signed AURA image path is known, while current instructions prohibit unlock/flash/unverified boot.

## Dependency roadmap

| Stage | Work and exit condition | Dependencies / gate |
|---|---|---|
| 1. Recovery readiness | Preserve rollback package, verify artifact provenance, document data-loss/recovery route | Backup readiness; current OOS14 baseline stays intact |
| 2. Kernel and boot feasibility | Reconcile `.640` images; identify header, DTB/DTBO selection, kernel config, modules, firmware and initramfs contract | Complete source inputs; do not repair existing vendor checkout |
| 3. Initial native Linux boot | Linux kernel reaches a minimal initramfs on CPH2411 | Currently blocked by locked AVB and no approved boot path; would require separate explicit approval if policy must change |
| 4. Display and touchscreen | Stable panel modes, brightness, suspend/resume, touch mapping and rotation | Board DTS, panel/touch identification, DRM/clocks/firmware |
| 5. Hardware enablement | USB, storage, charging, thermal, sensors, audio, GPU, Wi-Fi/BT, GPS, cameras, cellular each tracked with evidence | Each driver/firmware/board dependency; safety critical charging/thermal before sustained use |
| 6. Mobile UI and system services | Select shell and app packaging; verify keyboard, notifications, power management and permissions | Stable display/touch/input and base OS |
| 7. AURA AI | Local model runner, voice, assistant service and restricted tools | Stable OS, thermals, audio, storage, model/license decision |
| 8. AURA HackLab | Separate app, scoped lab inventory, safe skill library and delegated scanner workers | Permission broker, isolated lab, tool review |
| 9. AURA Trade | Separate app, provider abstraction, charts, announcements, deterministic indicators | Licensed data and canonical schema |
| 10. Paper trading and Time Machine | Historical replay, realistic fills/costs, out-of-sample and Monte Carlo reports | Explicit historical/simulation data rights; validated deterministic engine |
| 11. Optional broker integration | Authorized read-only portfolio/linking first, then user-confirmed orders | Broker authorization, SEBI/exchange compliance, secrets vault, kill switch |
| 12. Security and final validation | OS/app threat model, update/recovery, hardware, privacy and usability validation | All prior gates; no live trading during development |

## Immediate safe work sequence

1. Preserve the current logs and context; avoid changes to either vendor/kernel checkout.
2. Use the created read-only ADB script only when the phone is connected. It prints only a redacted inventory and stores logs under `C:\AURA\logs`.
3. Manually verify Wi-Fi association and Bluetooth discovery from Android Settings when convenient. Only record them as Android-tested after success; this says nothing about Linux support.
4. Next safe manual observations: touch response, speaker/microphone, MTP file transfer, camera preview, SIM registration, and GNSS outdoors. Commands or UI actions must be explained before asking you to run them.
5. Reconcile the zero-byte placeholders in `Recovery/OOS14` against the nonempty `Recovery/OOS14_GO` images using the original payload and a real Android image parser. Do not mix them into a candidate image.
6. Keep separate source acquisition/build/boot decisions for later; no image build or hardware-control writes were done here.

## Architecture work can proceed independently

The two-app, AI, trading and cybersecurity designs are documented now, but full app development waits for native boot feasibility and the target Linux mobile shell. Trade remains deterministic and paper-only; HackLab requires owned/authorized scope; AI is a constrained client. Market-data licensing for simulation is a particularly important Trade blocker.
