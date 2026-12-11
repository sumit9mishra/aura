# CPH2411 native Linux port assessment — 2026-12-12

## Decision

**Do not remove Android or install a Linux image on the CPH2411 yet.** The phone has Debian and two Qwen models available inside Android-hosted Termux/PRoot, but the native Linux image currently in AURA is not device-ready. A newly found MT6895 Linux 6.18 project is a useful porting lead, not a verified CPH2411 image.

## Current device state — read-only ADB

Captured at 2026-12-12 00:11:30 IST; serial omitted:

| Property | Result |
|---|---|
| Model / product | CPH2411 / OP5566L1 |
| Board | MT6895 |
| Build | CPH2411_14.0.0.640(EX01), Android 14 |
| Running kernel | 5.10.198-android12-9-o-gde711a41f199 |
| Active slot | `_b` |
| Bootloader | unlocked (`ro.boot.flash.locked=0`) |
| Verified Boot | orange; vbmeta device state `unlocked` |
| Android boot complete | yes |

Raw, serial-redacted evidence: `research files/logs/AURA_NativeLinux_ReplacementPreflight_20261212T001130IST.txt`.

## Newly found MT6895 Linux project

The public `MT6895-Mainline/rootfs` project has Debian/Mobian, Arch, and Nura userspace build paths and a Linux 6.18 kernel branch named `6.18-mt6895-oplus-qqcandy`. Its README says the tree builds a matched kernel Image, board DTB, modules, and a device-specific initramfs; its initramfs is embedded into that kernel and the boot contract uses `rdinit=/xinit`. It explicitly warns that build success is not proof of a phone boot or runtime hardware support, that the project does not pack `boot.img` or flash anything, and that userdata deployment erases user data.

### Exact-device compatibility status

- The project’s device table lists **qqcandy**, not CPH2411/`pickle`.
- The README’s marketing-name label “OnePlus Ace” is ambiguous. The matching kernel branch’s source/commit description identifies the board as **OPPO K10 21143 / OnePlus Ace Racing PGZ110**. The Ace Racing (`PGZ110`, `qqcandy`) is a different product from the OnePlus Ace / OnePlus 10R family (`PGKM10`, `pickle`; CPH2411 is the Indian 10R Endurance variant).
- A model-name or shared MT6895 SoC match does not make its board DTS, DTB, panel, touch, charger, battery profile, storage layout, calibration data, or firmware interchangeable. The project itself warns against reusing another board’s partition, charger, GPIO, firmware, touch, and fingerprint settings.
- Therefore the `qqcandy` image and its partition assumptions are **not an install candidate** for this CPH2411. Its source may still help identify upstreamable MT6895 drivers, but adaptation needs a CPH2411/`pickle` board tree and component-by-component comparison against the retained `.640` DTB/DTBO and vendor artifacts.
- The OnePlus 10R Android custom-kernel/ROM listings found in community indexes are Android builds; they do not establish a native Linux boot path.

### CPH2411 board information already established in AURA

The target is identified; the gap is a compatible native Linux port. AURA already has an extracted CPH2411 `.640` base DTB, the full DTBO inventory, an offline decompile of the exact base DTB, and an offline-applied entry-00 DTB. These are the concrete board facts available for a port:

| Area | Exact CPH2411 evidence | Porting status |
|---|---|---|
| SoC and board identity | Base FDT root `compatible = "mediatek,MT6895"`; live ADB reports `OP5566L1`, project ID 21862, board `mt6895` | Confirmed target |
| DT selection | Live `.640` boot reported `ro.boot.dtb_idx=0`, `ro.boot.dtbo_idx=0`; entry 00 includes project 21862 | Confirmed for stock Android; Linux DTB still needed |
| Display/touch | Entry-00 overlay contains Synaptics S3910 touch and BOE `nt37701a` / Tianma `ili7838a` alternatives | Stock overlay known; final physical panel variant and Linux driver route unresolved |
| Thermal | Base DT contains MT6895 LVTS, three board NTC providers, MT6363 and MT6368 PMIC-temperature providers | Exact stock provider set and module ABI/dependency chain statically mapped; mainline probe/cooling and safe cutoff unvalidated |
| Watchdog | Base DT node is compatible with `mediatek,mt6895-wdt` and legacy `mediatek,mt6589-wdt`; live stock module binds | Exact stock watchdog identity/binding known; Linux port/handoff/timeout/poweroff behavior unvalidated |
| Storage | Base DT has UFS host at `0x112b0000`, compatible `mediatek,mt8183-ufshci`, rails, reset and ICE-related properties | CPH2411-specific UFS support and actual rootfs layout need a Linux driver/DT crosswalk; never copy another device's partition map |
| USB | Base DT includes MT6895 SSUSB/MTU3 OTG and XHCI host nodes | Stock controller path known; Linux gadget/diagnostic function and role behavior unvalidated |
| Charging/battery | Base DT contains MT6375 charger, ADC, gauge, Type-C and battery-throttling nodes | Exact stock device description known; preserve CPH2411 calibration and establish Linux driver/profile/cutoffs |

Source for these entries: `research files/phase14-delivery/dtb-entry0.dts`, `research files/AURA_PHASE15_DTBO_SELECTION.md`, `research files/AURA_PHASE28A1_ENGINEERING_RESULTS.md`, and the live ADB record cited above. This is why we know which board to target; what remains uncertain is whether the available mainline tree can be adapted to it safely.

### Pinned reference source was inspected

Pinned branch commit `3e9df2e462107fcd597f00fdbdc8d9b8f40f36b1` (2026-10-02) source files were fetched into `research files2/NativeLinuxPort/qqcandy-source-snippets-3e9df2e/`; their SHA-256 hashes are in `research files2/NativeLinuxPort/qqcandy-source-snippets-3e9df2e/SHA256SUMS.txt`.

The source itself resolves the ambiguous device label:

- Its DTS model string is `OPPO K10 / OnePlus Ace Racing Edition (oplus qqcandy)` and its root compatible is `oplus,qqcandy`, `mediatek,mt6895`.
- The board’s documented display is Tianma NT36672C TDDI LCD, with touch on SPI2 in the vendor reference. Its DTS comments explicitly leave display, touch, and peripherals as later M2–M4 work; M1 is basic boot. The base xaga panel/touch stubs are disabled.
- Its battery include is labelled “PGZ110 (21143) BLP933 Battery Tables and Properties,” which is board-specific calibration data and must never be transplanted to CPH2411.
- The source documents no UART console for that board and uses its board-specific ramoops address as a debug path; neither setting is evidence for CPH2411.

This independently rules out treating the `qqcandy` profile as a nearly finished 10R image. Its SoC-level driver code may still be a porting reference, but the device tree, display/touch support, battery calibration, and debug setup are incompatible or unproven for CPH2411. A full source archive download is in progress in an isolated directory for possible offline build/test work; it is not an installation candidate.

## Why the existing AURA candidate cannot replace Android

The latest local gate record (`research files/AURA_PHASE28A_PROTECTED_BOOT_PREPARATION.md`) says:

1. `fastboot boot` is unsupported by this bootloader (`remote: unknown command`), so temporary boot is not a recovery-safe test route.
2. v0.3 uses the exact stock Android 5.10 kernel, but its initramfs starts an interactive root shell and has no usable thermal telemetry or USB diagnostic gadget. It is not an AURA Debian installation image.
3. v0.4 remains a prototype. Its physical thermal, watchdog handoff, SELinux, init, board bring-up, and abort behavior have not passed device validation.
4. Exact OOS14 `.640` boot-related files are hash-verified, but a hard-brick/service recovery route has not been demonstrated. A successful stock Android boot before experimentation does not prove restoration after a bad persistent kernel write.

Erasing Android now would leave no known-good Debian kernel/initramfs/rootfs tuple for this board and no proven route back from a failed persistent boot. It would risk a non-booting phone and would not accomplish a working Debian+LLM installation.

## Findings by evidence class

### Confirmed

- Read-only ADB currently sees the expected CPH2411, MT6895, OOS14 `.640`, slot `_b`, unlocked/orange state, and stock Android kernel release recorded above.
- Debian 13 ARM64 and Qwen3-0.6B and Qwen3-1.7B are present on the phone only inside Android-hosted Termux/PRoot. A touch-chat prototype has previously returned a real model response; it is not a separate native OS or APK.
- The MT6895 Linux 6.18 public build tree currently exposes a `qqcandy` profile and warns that build validation is not device boot validation.

### Inference

- The newer MT6895 tree can shorten a future CPH2411 port by providing SoC driver work, but a dedicated `pickle`/CPH2411 DTS, configuration, boot contract, firmware selection, and userspace hardware profile still need to be built and audited.
- The CPH2411 and PGZ110 may share substantial SoC-level blocks; this does not establish board-level compatibility.

### Unknown / not demonstrated

- Whether the new kernel tree includes enough board-neutral drivers to port CPH2411 efficiently.
- Whether a CPH2411-specific DTB and Linux kernel can initialize UFS, thermal protection, battery/charging, USB diagnostics, display, and touchscreen.
- Whether the CPH2411 LK accepts the mainline kernel/initramfs command line and image layout.
- Whether the proposed rootfs fits and can persist in an appropriate partition without destroying necessary calibration or boot/recovery data.
- A reliable restoration route after a failed persistent boot.

## Recommendation and next engineering milestone

Keep the current OOS14 Android installation intact while preparing the native replacement. The next milestone is **a CPH2411-specific kernel-port crosswalk**, using the exact retained `.640` DTB/DTBO/vendor module inventories as references and the new MT6895 Linux tree only as source. Produce a source-level matrix for CPU/interrupt/timer, UFS, USB, watchdog, thermal, charger/battery, display, touch, Wi-Fi/Bluetooth, audio, and suspend/power. Then build a matched CPH2411 Image + DTB + initramfs + Debian rootfs offline and validate it structurally and under emulation where applicable.

Do not use the `qqcandy` image, borrow its storage map, or erase Android. Re-open the physical install gate only after the CPH2411 artifacts are matched, thermal and poweroff behavior are defensible, a diagnostic return path is proven, and the recovery package/path is tested. The immediate measurable milestone is the **first CPH2411-specific Linux kernel/DTB build**, not OS replacement today.

## Sources

- [MT6895-Mainline rootfs README and device/build matrix](https://github.com/MT6895-Mainline/rootfs)
- [MT6895-Mainline kernel repository](https://github.com/MT6895-Mainline/linux)
- [qqcandy kernel branch source listing identifying the PGZ110/Ace Racing board](https://gitcode.com/Lazy918/xaga/tree/6.18-mt6895-oplus-qqcandy)
- [OnePlus model mapping: CPH2411/PGKM10 `pickle`, PGZ110 `qqcandy`](https://github.com/luckyzyx/MobileModels_Fork/blob/master/brands/oneplus_en.md)
- [CPH2411 Android kernel/ROM community listing](https://github.com/ravindu644/Droidspaces-OSS/blob/main/Documentation/community-supported-devices.md)
- [AURA Phase 28A protected boot decision](AURA_PHASE28A_PROTECTED_BOOT_PREPARATION.md)
- [AURA Phase 28A.1 source and thermal/watchdog results](AURA_PHASE28A1_ENGINEERING_RESULTS.md)

No device setting, boot state, partition, recovery image, model, or Android installation was changed during this assessment.
