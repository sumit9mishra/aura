**Project AURA can succeed as a native Linux mobile platform with its own assistant and two independent applications. I would not commit to delivering the complete vision on the OnePlus 10R within 3–6 months or ₹1,00,000.** The strongest path is to develop AURA on established mobile Linux hardware while keeping the CPH2411 as a separate, limited research effort.

I reviewed the workspace’s context and historical resume notes, the conclusions across the investigation phases, and the detailed boot, source, recovery, hardware, AI, security and application reports. I also checked current upstream documentation. This was a documentary assessment: I did not inspect raw logs, revalidate firmware bytes, run diagnostics, modify files or interact with the phone.

The evidence supports a more productive roadmap than the one currently recorded.

Your work has produced useful foundations: a preserved stock baseline, a documented OTA reference set, knowledge of the boot containers and AVB relationships, source snapshots, and a realistic inventory of unknown hardware dependencies. However, **ten investigation phases do not mean ten stages of OS development have been completed**. There is still no demonstrated custom kernel build, native userspace boot, graphical Linux session or native hardware functionality.

The [Phase 2 verification report](<C:/AURA/research files/AURA_OOS14_640_BOOT_IMAGE_VERIFICATION.md>) already records a canonical set of 42 reconstructed OTA targets. The unresolved Phase 10 comparison concerns another extraction set. That comparison is useful housekeeping, but it should not remain a prerequisite for portable software development.

I also found recommendations I would explicitly revise:

- The [Trade architecture](<C:/AURA/research files/AURA_TRADING_ARCHITECTURE.md>) says full implementation should wait for native boot and shell selection. Its data model, risk engine, paper ledger, replay engine and most UI work can start independently.
- The [Phase 10 source report](<C:/AURA/research files/AURA_PHASE10_KERNEL_SOURCE_PROVENANCE_STATUS.md>) makes an exact `.640` manifest a gate before any build. That is appropriate for claiming stock reproduction, but too restrictive for isolated experimental development.
- Early reports describe image parsing and WSL access as unresolved even though later phases advanced those areas. Historical reports should be treated as dated evidence; their “next action” sections are not all current instructions.
- No build has been attempted. Consequently, the evidence establishes **unproven buildability**, not that the source is impossible to build.

**The OnePlus 10R is a capable computer but a difficult foundation for your first mobile Linux port.** Its RAM and processor are attractive for applications; its undocumented hardware integration, bootloader behaviour and proprietary dependencies dominate feasibility.

The upstream MT6895 work cited in your notes describes early support for Xiaomi `xaga`, including an initramfs and serial console. Its reported testing depended on a modified, unpublished LK bootloader. This supports the possibility of Linux execution on the SoC, but provides no ready CPH2411 boot or smartphone stack. [MT6895 upstream discussion](https://lore-kernel.gnuweeb.org/linux-input/20261123-initial-mt6895-v3-3-95c46597e63d%40gmail.com/T/).

My assessment of the individual subsystems is:

| Capability | Practical assessment for CPH2411 | What would establish progress |
|---|---|---|
| Minimal native Linux boot | Plausible after a valid boot route and handoff are established; currently blocked by the locked boot policy | Repeated boot into a native initramfs with observable output |
| Downstream kernel reuse | Most plausible early CPH2411 route; still requires compatible configuration, modules, firmware and userspace interfaces | A documented kernel/module combination running Linux userspace |
| Mainline migration | A substantial independent porting programme; unlikely to be a near-term route to a complete phone | Board support plus working clocks, power, storage, display and other drivers |
| Display and touch | More approachable than cellular or camera, but panel driver files alone are insufficient | Correct panel, DSI pipeline, touch firmware, input mapping and reliable wake |
| GPU acceleration | Possible in principle; no demonstrated CPH2411 integration | Working kernel GPU driver, firmware, memory management and Mesa userspace |
| Wi-Fi and Bluetooth | Vendor material provides leads; substantial integration remains | Association, reconnection, pairing, coexistence and suspend tests |
| USB and storage | Reasonable early targets with a compatible downstream kernel | Reliable console/data transport and controlled filesystem access |
| Audio and microphone | High effort: DSP firmware, codec/amp routing and policy matter | Playback, recording and call routing across suspend/resume |
| GNSS and sensors | Unknown effort; likely firmware/service dependencies | Repeatable fixes and sensor readings with correct calibration and power behaviour |
| Camera | Very high effort; sensor recognition is a small part of a usable camera | ISP pipeline, capture, exposure, autofocus, processing and acceptable image quality |
| Mobile data and SMS | High risk and unproven | Modem control, SIM handling, registration, data sessions and messaging |
| Calls and VoLTE | One of the largest delivery risks | IMS registration, carrier compatibility, call audio and incoming calls while suspended |
| Battery, charging and thermals | Essential early safety work | Correct telemetry **and** protective control, power limits and charging behaviour |
| Suspend and daily reliability | A separate integration problem spanning most subsystems | Long-duration idle, reliable wake sources and acceptable battery drain |

Mesa currently lists Mali-G610 support. That is encouraging, but GPU-family support does not establish MT6895 platform integration or the phone’s display-controller support. Mesa itself distinguishes the GPU from the display controller. [Mesa Panfrost documentation](https://docs.mesa3d.org/drivers/panfrost.html).

Cellular deserves particular emphasis. A working mobile-data connection does not establish voice calling. Installing ModemManager does not automatically provide a control interface for MediaTek’s CCCI stack, and VoLTE introduces IMS, provisioning, audio and carrier-specific dependencies. A phone that misses calls while suspended has not passed a connected-phone milestone.

Even purpose-built Linux hardware continues to expose these integration problems: PINE64 documents PinePhone Pro suspend, modem and call-audio limitations. This is evidence that reliability requires sustained engineering beyond first boot. [PinePhone Pro software state](https://pine64.org/documentation/PinePhone_Pro/Software/Software_state/).

**Exact `.640` source reproduction should become one research objective, rather than the dependency for the entire project.**

There are three different engineering questions:

1. Can we reproduce OnePlus’s stock `.640` kernel?
2. Can we build a suitable experimental kernel for this hardware?
3. Can we develop portable AURA services and applications?

Only the first inherently requires establishing the stock source/build relationship. The second needs a defensible configuration and compatibility plan, but may use a different source revision. The third does not depend on the CPH2411 kernel at all.

A further candidate for future assessment is retaining the extracted stock kernel and its matching modules while changing the early userspace. That could avoid reproducing the kernel for an initial experiment. It is **not a demonstrated boot path**: the bootloader must accept the resulting image, the kernel configuration must support the chosen userspace, and the ramdisk, firmware and bootloader handoff must work.

Likewise, a separately built `.500` experimental kernel might be useful without claiming `.640` equivalence. It must not be assumed compatible with `.640` binary modules. Android’s KMI guarantees operate under specific configuration, toolchain, branch and symbol constraints. Matching version text or `vermagic` is insufficient. [AOSP KMI requirements](https://source.android.com/docs/core/architecture/kernel/stable-kmi).

The `.640` question remains valuable for maintenance and debugging. I would give it a bounded investigation window and a named external dependency when local evidence is exhausted.

The architecture choices compare as follows:

| Approach | Engineering value | Recommendation |
|---|---|---|
| Native Linux userspace with the OnePlus downstream kernel | Closest existing kernel to the hardware; can satisfy native Linux goals if Android userspace is replaced | Candidate for a limited CPH2411 experiment |
| Mainline Linux on CPH2411 | Better potential maintenance path, but requires substantial hardware enablement | Long-term research; do not make it the initial delivery dependency |
| Linux host using Android vendor services through Halium/libhybris | Can reuse otherwise inaccessible hardware services; retains Android dependencies | Consider only if you explicitly accept that dependency boundary |
| Android-based transitional platform | Useful for app development and comparative measurements | Optional development environment; outside your final OS requirement |
| Existing mobile Linux distribution on supported hardware | Reuses years of hardware and system integration work | Recommended foundation for the first AURA release |

Droidian documents its use of a Halium container and libhybris. The Linux host is not simply Linux running inside Android, but Android components remain part of its hardware stack. Your strict final requirement should therefore not silently be interpreted as accepting it. [Droidian architecture FAQ](https://docs.droidian.org/docs/faq/).

Ubuntu Touch also uses Halium on many supported phones. Its versioned vendor-stack requirements mean “this device runs Android 14” does not establish port compatibility. [UBports porting architecture](https://docs.ubports.com/en/latest/porting/introduction/Intro.html).

For the native route, I would start with **Debian/Mobian and an existing mobile shell**, retaining AURA as a separately maintained set of packages and services. Phosh is a sensible initial choice; Plasma Mobile is also viable, especially if you prefer Qt/QML. Plasma Mobile is a shell and application ecosystem, not a substitute for device drivers. It can be developed on an ordinary desktop. [Plasma Mobile architecture](https://plasma-mobile.org/about/).

The ecosystem your documents call postmarketOS is currently presented as **Nura** on its official website. It remains another useful native Linux foundation and hardware-enablement community. [Official project site](https://nura.eco/).

I would choose hardware in this order:

| Candidate | Why it improves your position | Remaining limitation |
|---|---|---|
| **OnePlus 6/6T**, preferably a healthy higher-memory unit | Established mainline-oriented mobile Linux work; listed in Mobian’s first support tier | Old batteries and components; exact carrier/VoLTE and security limitations still need acceptance |
| **Pixel 3a** | Another first-tier Mobian device; useful reference for an established mobile Linux stack | Less memory headroom for local AI |
| **PinePhone/PinePhone Pro** | Designed for Linux development, with documented hardware and accessible development facilities | Performance, memory, availability and phone reliability require careful evaluation |
| **Fairphone 4/5** | Relevant supported ecosystem and repairability | Mobian currently labels their native support experimental; stronger Ubuntu Touch support uses a different architecture |

These are development candidates, not unconditional purchase recommendations. Mobian’s current device list distinguishes the mature Android-origin ports from experimental Fairphone support. [Mobian device tiers](https://wiki.debian.org/Mobian/Devices). Ubuntu Touch’s Fairphone 4 page still marks VoLTE partial, illustrating why a supported-device label is insufficient for your carrier requirements. [Fairphone 4 feature matrix](https://devices.ubuntu-touch.io/device/fp4/).

**My recommendation is a two-device strategy:** preserve the OnePlus 10R research and use an established Linux target to deliver AURA. Keep your existing daily-use phone until the replacement passes its reliability requirements.

The five most significant blockers are:

1. **An accepted boot path and recovery plan for CPH2411.** Community Android ROM documentation names `.640`, but it does not demonstrate native Linux boot, temporary boot or guaranteed recovery. [Exact-device maintainer requirements](https://github.com/Oneplus-10R/releases).
2. **A complete hardware integration stack.** Kernel configuration, modules, board description, firmware and userspace services must agree.
3. **Modem/IMS/VoLTE and suspended incoming calls.** This can prevent daily-phone use even after most other features work.
4. **Power, thermal, charging and suspend integration.** These determine safety, battery life and sustained performance.
5. **The scope and maintenance workload.** One person is currently attempting an OS port, mobile product, AI platform, security application and financial application together.

Several additional requirements deserve explicit ownership: encrypted storage and key recovery; hardware-backed secrets where available; lock-screen security; signed updates and rollback; kernel and firmware vulnerability handling; accessibility; backup/restore; application lifecycle; licensing and redistribution of firmware; and the availability of essential personal applications.

In particular, Android banking or UPI applications will not become native Linux applications because the hardware works. Define acceptable banking, messaging and authentication workflows before declaring the OS a daily replacement.

An unlocked device also changes the physical-security model. Signed AURA updates would help protect update delivery, but would not automatically recreate the stock OEM boot trust chain. Custom-key enrollment and safe relocking must be demonstrated per device, not assumed. [AOSP bootloader security behaviour](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking).

The five architectural decisions I would make are:

1. **Build AURA as a maintained distribution integration over an existing Linux base**, with a small, reviewable set of changes.
2. **Separate device enablement from AURA product development**, so a stalled driver does not stall every application.
3. **Keep HackLab and Trade independently installable**, with separate identities, stores, permissions and release schedules.
4. **Make AI optional and unprivileged**, with deterministic services enforcing authorization.
5. **Treat recovery, updates and resource management as core OS features**, alongside the UI.

**The local AI component is achievable at a useful, limited scope.** The phone’s 12 GB RAM is sufficient to investigate compact quantized models, but RAM capacity does not establish good latency, temperature or battery life.

These are planning estimates, not measurements on your phone:

| Model size | Approximate Q4 weight footprint | Recommended role |
|---|---:|---|
| 1–2B | 0.7–1.5 GB | First offline assistant: retrieval, short explanations and bounded intent proposals |
| 3–4B | 2–3 GB | Optional higher-quality mode after measurement |
| 7–8B | 4–5.5 GB | Experimental; too costly to make the default initially |

Runtime buffers, context/KV cache, speech models and the rest of the OS require additional memory. Start with one generation, a short context and capped output. The existing SmolLM2-1.7B and Qwen3-4B candidates are reasonable benchmark references; they should compete on your actual tasks rather than be selected purely by size. [SmolLM2 GGUF model](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF), [Qwen3-4B model](https://huggingface.co/Qwen/Qwen3-4B).

Plan for CPU inference first. MediaTek documents NeuroPilot support across Linux and Android, and lists Dimensity 8100 in its platform material. This does **not** establish a usable standalone CPH2411 Linux driver/runtime or LLM operator path. “No validated path for our device” is the accurate conclusion; “MediaTek AI never works on Linux” would be wrong. [MediaTek AI platform](https://www.mediatek.com/technology/ai), [NeuroPilot platform documentation](https://developer.mediatek.com/ai/6423c8b6c612745b3a4baa2c.html).

My AI design would include:

- Local text and document retrieval first; push-to-talk speech after audio works.
- An unprivileged inference process with memory, CPU and generation limits.
- Immediate cancellation and reduced priority when calls, thermal limits or memory pressure require it.
- Separate app histories, retrieval permissions and caches.
- Typed tool requests checked by a separate permission service.
- Optional remote inference only with explicit data-sharing controls.
- Working phone, Trade and HackLab functionality when AI is stopped or unavailable.

Do not promise a token rate yet. A useful **evaluation target**, rather than a forecast, is a short warm response beginning within five seconds while the UI stays responsive. Measure cold load, sustained generation, memory, energy and task accuracy separately.

For **HackLab**, begin with local document/file analysis, findings, remediation and a scoped workstation-job interface. Heavy reverse engineering and lab workloads belong on the workstation. Native phone Wi-Fi monitor mode is a separate driver/hardware question.

For **Trade**, begin with a deterministic research engine and paper ledger. Preserve the existing separation between replay, backtesting and Monte Carlo simulation. Ten thousand synthetic paths reduce sampling noise under a chosen model; they do not create ten thousand independent histories or prove profitability.

There is a material data constraint: clause 7.4 of NSE’s linked policy explicitly addresses provision of data to virtual-trading or simulation activities. Do not assume buying a feed resolves this automatically. Establish the exact permitted use with the provider/exchange; develop the software against synthetic data meanwhile. [NSE policy, clause 7.4](https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_Data_Sharing%26Usage_Policy.pdf). Live broker integration remains a later, separately reviewed product stage.

**The following feasibility scores are engineering judgments, not statistical probabilities or completion percentages.** They assume roughly 15–20 focused hours weekly, a 24-month horizon, selective expert help and later authorization for any required device changes.

| Milestone | CPH2411 as sole target | Established Linux reference hardware |
|---|---:|---:|
| Portable AURA proof of concept | 90/100 | 90/100 |
| Repeatable native Linux boot | 50/100 | 90/100 |
| Graphical Linux handheld | 35/100 | 85/100 |
| Connected smartphone including usable calls/SMS/data | 15/100 | 60/100 |
| Useful local AI on a graphical device | 30/100 | 75/100 |
| Reliable personal daily-use OS | 5/100 | 40/100 |

The CPH2411 AI score includes the hardware-port dependency; portable assistant development itself is much more feasible. Under the **current locked-boot/no-device-change constraints**, an on-device custom Linux boot has no established executable route.

I would use these milestones. Effort means focused engineering time; stages overlap and calendar time will be longer.

| Milestone | Objective and dependencies | Deliverable and measurable exit gate | Effort, difficulty and principal risk |
|---|---|---|---|
| **Minimum viable proof of concept** | Choose an existing Linux base; define app/service boundaries | Desktop/VM AURA session; independent app prototypes; offline assistant; demonstrate denied cross-app access and continued operation with AI stopped | **4–8 weeks**, moderate. Main risk: excessive feature scope |
| **Bootable native prototype** | Supported target, accepted recovery plan and later device authorization | Repeatable native boots, accessible diagnostics and a demonstrated restore path; proposed gate: ten successful boots | **2–6 weeks on supported hardware**, high. CPH2411 could consume months or remain blocked |
| **Graphical Linux handheld** | Display, touch, storage, audio and safe power behaviour | Usable shell and both apps; repeated suspend/wake; no critical thermal/control failure; proposed gate: 100 cycles plus an eight-hour session | **6–12 weeks**, high. Main risk: power and driver interactions |
| **Functional connected smartphone** | Modem interface, audio routing, carrier/IMS and wake integration | Data, SMS and two-way calling, including incoming calls while suspended; proposed gate: two-week controlled trial with no unexplained missed events | **3–9+ months**, very high. Main risk: unsupported modem/IMS dependencies |
| **AI-enabled smartphone** | Stable resource and thermal management; audio for voice | Measured offline task quality, latency and energy; AI failure cannot disrupt calling or UI; bounded permissions verified | **4–8 weeks integration**, medium/high, after portable AI work. Main risk: sustained resource pressure |
| **Reliable daily-use OS** | All personally essential features, updates, encryption and recovery | 30-day personal trial, update/rollback drills, acceptable battery life, required camera/GNSS/app workflows and independent security review | **6–18+ additional months**, very high. No-go if essential communication, safety or recovery remains unreliable |

These gates are proposed minimum acceptance targets, not certification standards. Emergency-call behaviour needs an appropriate lawful test arrangement; routine testing must not place calls to emergency services.

My calendar estimate is:

| Scenario | Useful prototype | Limited personal smartphone | Dependable daily replacement |
|---|---|---|---|
| **Best case: supported hardware and disciplined scope** | 3–4 months | 6–12 months | 12–18 months, conditional on existing carrier support |
| **Expected case: part-time solo work with selective help** | 4–6 months | 12–24 months | 24–36 months, potentially with accepted feature limitations |
| **Worst case: CPH2411 remains the sole target** | Some portable components still ship | Hardware integration can consume years | May never meet the complete requirements |

The 3–6 month goal is reasonable for a demonstrable AURA prototype. It is not a credible commitment for an entirely enabled, secure CPH2411 smartphone.

Your laptop is sufficient for application development, modest local inference experiments and controlled kernel builds. The saved WSL inventory reports approximately **7.4 GiB visible to Debian**, despite 16 GB physical RAM. It also distinguishes the large virtual filesystem capacity from approximately 136 GB physical free space. Those limits need to inform later build planning. [Recorded host inventory](<C:/AURA/research files/AURA_PHASE7_ACTIVE_WSL_SESSION_INVENTORY.md>).

More storage and a supported target will help more immediately than a powerful new workstation. Cloud resources can accelerate builds and CI; they cannot replace physical modem, charging or suspend tests.

I would allocate the initial ₹1,00,000 approximately as follows. These are spending limits, not verified vendor quotations:

| Purpose | Allocation |
|---|---:|
| Supported reference phone and battery/accessory allowance | ₹20,000 |
| Additional storage and independent backup | ₹15,000 |
| USB/power measurement and development accessories | ₹10,000 |
| Specialist feasibility/architecture review | ₹30,000 |
| CI, hosting and permitted development services | ₹10,000 |
| Contingency | ₹15,000 |

That can fund a serious prototype while you contribute the labour. It cannot purchase a complete MT6895 port. For continued personal-product development, a **₹2–5 lakh planning envelope over 1–2 years**, excluding your time, is more realistic. Sustained specialist driver and telephony work would require substantially more and should be funded against specific deliverables, not an open-ended promise.

Your SRE experience is valuable for reproducibility, observability, deployment, updates and failure handling. The largest expertise gap is board bring-up and mobile power/telephony integration. AI assistance can accelerate code comprehension and routine engineering, but it cannot verify electrical assumptions, replace device measurements or supply missing proprietary knowledge.

For the next year, I would prioritize:

| Horizon | Priority and expected result |
|---|---|
| **30 days** | Define a narrow AURA v0.1; choose a reference platform; create portable app/service contracts; begin desktop prototypes when implementation is authorized. Cap further CPH2411 provenance research at a small fixed time budget |
| **90 days** | Demonstrate separate HackLab and Trade packages, deterministic paper trading on permitted/synthetic data, offline AI and enforced app boundaries; establish a supported Linux hardware baseline |
| **180 days** | Deliver a graphical AURA handheld with measured power/AI behaviour and dependable basic services. Make a CPH2411 go/no-go decision based on concrete boot/build evidence |
| **365 days** | Target a controlled personal beta with updates, restore, encryption and carrier validation. Add features only when the reliability baseline survives them; keep broker execution optional |

I would **stop** repeating inventory phases without a new decision to resolve, treating `.640` reproduction as a universal gate, and postponing application work until the hardest hardware target succeeds.

I would **continue** preserving the firmware and source evidence, maintaining explicit confidence labels, protecting the incomplete checkout, and requiring a separate decision before device changes.

I would **start** delivering a small portable AURA system, working with an established mobile Linux community, measuring resource use, and seeking a specialist review focused on the CPH2411 boot/power/modem risks.

If I were responsible for delivery, I would put roughly **70% of effort into portable AURA software, 20% into supported-device integration and 10% into bounded CPH2411 research**. The first release would be a native Linux handheld with a useful offline assistant, a limited HackLab workflow and a correct paper-trading engine. The OnePlus 10R would join the supported hardware list only when its evidence justified that commitment.