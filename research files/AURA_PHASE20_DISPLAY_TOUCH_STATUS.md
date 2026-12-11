# AURA Phase 20 — Display and Touch Preparation

**Status: OFFLINE PREPARATION COMPLETE / HARDWARE UNVERIFIED.**

## Evidence from retained exact-device artifacts

- The OOS14 `.640` DTBO contains 19 entries. Entries 00, 04 and 08 parse and apply offline to the retained MT6895 base DTB. All include project-family support for 21862 and Synaptics S3910 touchscreen data; their markers/properties differ.
- Candidate display strings in those overlays and retained vendor sources include BOE `nt37701a` and Tianma `ili7838a`; both are alternatives. The exact installed panel, actual LK-selected DTBO, project-specific fixups, reset/regulator/clock wiring and active touch firmware are **unknown**.
- The exact stock `.640` configuration contains vendor panel modules for the BOE NT37701A and Tianma ILI7838A variants and `CONFIG_TOUCHPANEL_SYNAPTICS_TCM_S3910=m`. This proves the stock kernel was built with those driver options, not that upstream/mainline Linux can drive these parts or that either BOE/Tianma panel is in this handset.
- Android previously exposed 1080×2412 modes and a `touchpanel` input device. That is evidence only for the Android stack.

## Implementation boundary

No panel or overlay was selected. No stock DTBO or handset state was changed. Mainline DRM/DSI, panel sequencing, Synaptics TCM firmware, input coordinates, suspend/resume, brightness and rotation have not been tested on native Linux. Reusing the exact `.640` kernel may preserve OEM display code, but userspace display still depends on its vendor driver interfaces and module/provider initialization.

## Next engineering work

1. Preserve the exact `.640` base DTB/DTBO and panel/touch driver/module provenance.
2. Identify the physically installed panel and active touch component from read-only stock evidence that is already accessible or owner-provided; do not infer from family candidates.
3. Trace LK DTBO selection and panel/touch probe logs from existing artifacts, recording gaps where Android permissions hide data.
4. Prepare an isolated DRM/DSI and input-event test harness that requires no physical writes.
5. Keep display/touch out of the first native boot. The first device milestone should be bounded PID 1/local or controlled USB diagnostics after boot acceptance, thermal, SELinux and recovery gates pass.

Evidence: [Phase 15 DTBO comparison](AURA_PHASE15_DTBO_SELECTION.md), [`phase14-delivery/dtbo-inventory.json`](phase14-delivery/dtbo-inventory.json), [stock config](phase15-delivery/kernel-analysis/stock.config), and [Phase 16 live preflight](AURA_PHASE16_LIVE_DEVICE_PREFLIGHT.md).
