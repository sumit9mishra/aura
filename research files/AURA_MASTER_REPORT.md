# Project AURA Master Feasibility Report

**Evidence cut-off:** 8 December 2026  
**Device baseline:** OnePlus 10R CPH2411, OxygenOS 14.0.0.640(EX01)  
**Status:** Read-only feasibility assessment and architecture plan; no image was built or booted.

## Executive finding

Project AURA is technically plausible as a long-term native Linux port, but the CPH2411 is not currently a supported Linux phone. The present state is an Android device with a device-specific Android 5.10 kernel, substantial MediaTek/Oplus vendor integration, a locked AVB chain, and incomplete standalone build inputs. The phone is confirmed locked and verified-boot green. Under the current instruction to keep the bootloader locked and make no partition changes, there is no verified route to boot an unsigned AURA image. Native Linux execution on this handset is therefore **blocked**, pending an OEM-signed Linux path or a later, separately authorized change to the boot policy.

The earliest achievable work is off-device: finish matching the OOS14 images to their OTA provenance, document the board-specific boot contract, validate stock hardware from Android, and prepare a clean, reproducible build plan. Do not treat a generic MT6895 kernel or another phone's device tree as a CPH2411 image.

The software product should remain three separate concerns: a base mobile OS, **AURA HackLab**, and **AURA Trade**. The two user-facing apps need independent launchers, icons, settings, permission grants, update packages, and private data stores. They may call a shared AURA AI broker and common OS services through narrow, auditable interfaces.

## Confirmed baseline

- ADB identifies model `CPH2411`, device `OP5566L1`, platform `mt6895`, Android 14 / SDK 34, build `CPH2411_14.0.0.640(EX01)`, security patch `2024-10-05`.
- Live kernel: `5.10.198-android12-9-o-gde711a41f199`; active slot suffix `_b`.
- Bootloader reports locked, vbmeta device state locked, verified boot green; user data encryption is enabled.
- Wi-Fi and Bluetooth settings are on and their vendor modules are loaded. This session did not perform a Wi-Fi scan/association or Bluetooth discovery.
- Android reports an internal 1080×2412 display with 60/90/120 Hz modes, a `touchpanel` input device, five camera HAL devices, and thermal/sensor service data. These are stock Android observations, not Linux support tests.
- ADB-over-USB works. This does not establish MTP, USB host/OTG, charging control, or USB-C display support.
- Read-only logs are in [`logs/`](logs/). Phone serials are intentionally omitted.

## Source and boot feasibility

The CPH2411 OOS14 kernel checkout is clean at `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`, whose commit subject identifies a `.500(EX01)` snapshot. The live `.640` phone kernel has the same reported vermagic string as the extracted `.640` Wi-Fi/Bluetooth modules, but matching vermagic alone does not prove the checked-out `.500` source reproduces the `.640` binary. The standalone build entry points, `.config`, and `mt6895_defconfig` are absent; the vendor module checkout has 9,812 existing deleted tracked paths. That checkout is preserved unchanged.

The OOS14 image outputs are split between two extraction directories. `Recovery/OOS14` has a 64 MiB `boot.img`, while its `vendor_boot.img` and `dtbo.img` are empty placeholders. `Recovery/OOS14_GO` has a 64 MiB `vendor_boot.img`, a 3,006,464-byte DTBO image, vendor/ODM module images, and vbmeta images, but no boot image. Its local checksum manifest passed earlier; this verifies consistency with that local manifest, not OEM provenance or bootability. The vendor_boot header begins `VNDRBOOT`, version 4, with a 4096-byte page size. The DT table has 19 entries. A full Android image unpacker is not installed, so the ramdisk layout, DTB contents, AVB chain, and cross-image version alignment still need parser-backed verification.

The OTA partition map and live block-name listing show A/B `boot`, `vendor_boot`, `dtbo`, and `vbmeta` partitions plus `super` and encrypted `userdata`. No partition contents were read. AOSP boot documentation explains that `boot`, `vendor_boot`, DTB and ramdisk roles vary by header/version; the CPH2411 layout must be established from its own images rather than assumed from a generic-boot recipe. The phone's AVB state is locked/green; Android's verified-boot chain is designed to reject images outside the trusted chain. The current no-unlock/no-flash rule is therefore a concrete boot gate, not a build-system issue.

Upstream work for MT6895 is early. The initial SoC/device-tree patch series describes Xiaomi Poco X4 GT (`xaga`) support, not OnePlus CPH2411. A substantial MT6895 clock-controller series was posted on 7 December 2026; its posted status is not evidence that it has merged or that it supports this board. No exact CPH2411 mainline board port was found in the sources reviewed.

## Hardware conclusion

The main blockers are the MT6895 clock/power and multimedia integration, exact board DT and selected DTBO, panel/touch variant, vendor-only Wi-Fi/Bluetooth/GPS firmware and drivers, Android audio/camera/ISP pipelines, modem/IMS integration, charging control, and the locked boot chain. CPU boot and a minimal initramfs are more plausible than a usable phone. A Linux shell without display, touch, radio, audio, suspend, charging, or recovery would not meet the project goal.

See [`AURA_BOOT_FEASIBILITY.md`](AURA_BOOT_FEASIBILITY.md), [`AURA_HARDWARE_SUPPORT_MATRIX.md`](AURA_HARDWARE_SUPPORT_MATRIX.md), and [`AURA_RECOVERY_AND_RISK.md`](AURA_RECOVERY_AND_RISK.md).

## Application and assistant architecture

### AURA HackLab

Independent security research application for owned or explicitly authorized systems. It should manage written scope, approved scan profiles, evidence, findings, remediation, cleanup, and audit trails. Large GUI/reverse-engineering and active testing tools belong on a separate lab workstation or isolated VM; the phone can be a client/controller once native Linux and network permissions are understood.

### AURA Trade

Independent NSE/BSE market research and paper-trading application. A provider adapter normalizes quotes, candles, instrument masters, corporate actions, filings and news. Deterministic code computes indicators, risk, position size, fills and statistics. The UI explains assumptions and uncertainty. Paper mode is the only development mode. Direct real-time exchange licensing has material cost and data-use conditions; exchange data must not be scraped or redistributed. In particular, NSE's published data policy restricts market data used by virtual-trading/simulation products, so an explicit suitable licence is a gate for Time Machine datasets. [NSE data policy](https://betanseapi.nseindia.com/static/market-data/nse-data-policy) and [NSE tariffs effective 1 April 2026](https://www.nseindia.com/static/market-data/products-tariff).

### Shared AURA AI

Use a small offline-capable model as an optional explanation and retrieval layer. A 1.7B–4B quantized CPU model is the prudent first evaluation band for this 12 GB handset; runtime, KV cache, the mobile shell, databases and other apps compete for RAM, and throughput/heat are unmeasured. AURA AI must not supply authoritative prices, risk calculations, broker orders, root shells, or unreviewed tool calls. Deterministic app APIs remain authoritative. See [`AURA_AI_ASSISTANT_ARCHITECTURE.md`](AURA_AI_ASSISTANT_ARCHITECTURE.md).

## Feasibility by deliverable

| Area | Finding | Complexity | Current blocker |
|---|---|---:|---|
| Native Linux boot | Possible in principle; blocked under present locked-boot policy | Very high | No known OEM-signed Linux path; no device boot experiment allowed |
| Minimal kernel/initramfs | Feasible after board DTS/build inputs are assembled | Very high | Incomplete standalone build inputs and vendor dependency tree |
| Usable mobile hardware | Experimental, not established | Very high | Board-specific display, radio, multimedia, modem, PMIC and firmware work |
| Separate HackLab and Trade apps | Architecturally feasible | Medium/high | Wait for target OS shell and service APIs before full implementation |
| Local AI | Feasible for compact quantized models | Medium | No native Linux runtime/thermal benchmark or hardware acceleration proof |
| Indian market-data app | Feasible with licensed feeds | Medium/high | Data entitlements, simulation rights, and source-specific API terms |
| Real broker orders | Technically possible through an authorized broker adapter | High | Broker/SEBI onboarding, compliance, credential handling, and explicit user approvals |

## Feature-level feasibility

| Feature | First useful form | Connectivity / hardware needs | Complexity | Main gate |
|---|---|---|---:|---|
| Native OS boot | UART/ADB-equivalent console and minimal initramfs on the exact board | Device boot path and storage; current locked AVB blocks unsigned image | Very high | No OEM AURA signing path; no device boot is authorized |
| Display and touch | Basic compositor, panel modes and direct input | Exact panel/overlay, DSI, regulators, clocks, touch controller and firmware | Very high | Active panel/overlay and Linux drivers are unknown |
| Wi-Fi and Bluetooth | Join a network and discover/pair a known device | Board RF, power sequencing, firmware and supported drivers | High | OOS vendor modules depend on Android integration; Linux support unproven |
| NSE/BSE tracking | Watchlists, timestamped quotes and exchange/index overview | Network and licensed provider entitlement | Medium | Provider must cover instruments/exchange and permitted app use |
| Charts, news and announcements | Historical OHLCV charts with links to licensed news/disclosures | Network for updates; licensed or official feeds | Medium | Coverage, retention and redistribution terms vary |
| Technical analysis | Deterministic indicators on validated candles | Local CPU; input data source and timestamps | Medium | Validation and corporate-action adjustments |
| Trader entry/exit, risk and budget | Explainable setup, stops/targets, sizing and risk limits | Local deterministic engine; quote freshness for current plan | Medium/high | User-defined assumptions and data quality; never a guaranteed signal |
| Alerts and dashboard | Local risk/data-age alerts and portfolio/risk summary | Background service and notifications; network for live events | Medium | Native notification and suspend behavior not yet available |
| trader-timemachine / 10,000-run simulations | Replay and Monte Carlo/resampling on a legal historical set | Local CPU; licensed point-in-time data | Medium/high | NSE data-use rights for simulation, plus leakage/cost model controls |
| Paper trading | Local simulated ledger with fees, slippage, gaps and audit log | Local storage; historical or live/delayed market input | Medium | Data entitlements and fill assumptions; real orders stay disabled |
| Optional broker adapter | Read-only account sync, then separately gated order path | Network, authorized broker API and secure backend/key storage | High | Broker terms, SEBI framework, strong re-auth and explicit order review |
| AURA HackLab | Offline learning, file analysis, findings and remediation workflow | Local storage; active scanning needs scoped network path | Medium/high | Written authorization; heavy tools/VMs better on workstation |
| Local AURA AI | Text explanation/search with compact quantized model | CPU/RAM/storage; no NPU assumption | Medium | Benchmark speed, memory and sustained thermals on Linux |
| Offline voice | Push-to-talk ASR/TTS prototype | Microphone/audio route and local speech models | High | Linux audio, codec routing and voice model footprint unknown |

## Deliverables

- Device feasibility: [boot](AURA_BOOT_FEASIBILITY.md), [support matrix](AURA_HARDWARE_SUPPORT_MATRIX.md), [recovery/risk](AURA_RECOVERY_AND_RISK.md), [next steps](AURA_NEXT_STEPS.md).
- Trade: [architecture](AURA_TRADING_ARCHITECTURE.md), [data sources](AURA_INDIAN_MARKET_DATA_SOURCES.md), [risk engine](AURA_TRADING_RISK_ENGINE.md), [Time Machine](AURA_BACKTESTING_AND_TIMEMACHINE.md), [broker integration](AURA_BROKER_INTEGRATION.md).
- HackLab and shared controls: [cybersecurity architecture](AURA_CYBERSECURITY_ARCHITECTURE.md), [tool inventory](AURA_SECURITY_TOOL_INVENTORY.md), [permissions/safety](AURA_PERMISSION_AND_SAFETY_MODEL.md), [AI architecture](AURA_AI_ASSISTANT_ARCHITECTURE.md).
- Machine-readable support records: [`hardware/matrix.csv`](hardware/matrix.csv).
- Session logs and progress: [`logs/`](logs/), [`Project_AURA_Progress_2026-12-08.md`](Project_AURA_Progress_2026-12-08.md).

## References

- [OnePlus 10R specifications](https://www.oneplus.in/10r/specs)
- [AOSP generic boot partition](https://source.android.com/docs/core/architecture/partitions/generic-boot?hl=en), [AOSP vendor_boot partitions](https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions), [Android Verified Boot](https://source.android.com/docs/security/features/verifiedboot?authuser=00)
- [MT6895 initial Linux support discussion](https://lore-kernel.gnuweeb.org/linux-input/20261123-initial-mt6895-v3-3-95c46597e63d%40gmail.com/T/), [MT6895 clock support series](https://lore-kernel.gnuweeb.org/all/20261207-clk-mt6895-v1-0-50b3bea13c96%40gmail.com/T/)
- [NSE data policy](https://betanseapi.nseindia.com/static/market-data/nse-data-policy), [Zerodha Kite API pricing](https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/what-are-the-charges-for-kite-apis), [SEBI retail algo trading circular](https://www.sebi.gov.in/legal/circulars/feb-2025/safer-participation-of-retail-investors-in-algorithmic-trading_91614.html)
