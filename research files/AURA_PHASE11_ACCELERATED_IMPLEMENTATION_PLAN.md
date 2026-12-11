# AURA Phase 11 — Accelerated Implementation Plan

Date: 9 December 2026. Target: CPH2411 / MT6895, preserved OOS14 .640 baseline. Phase 11 is complete as a planning and read-only inspection phase; Phase 12 has not started.

## Decision

Primary: **reuse the verified .640 stock kernel with a minimal native ARM64 BusyBox initramfs**. Retain the corresponding stock DTB/DTBO, module and firmware references. This avoids a kernel compiler/configuration/ABI problem for the first userspace experiment. It does not avoid image acceptance, ramdisk composition, driver loading or console problems. Native userspace is feasible from configuration evidence, but physical bootability is unproven.

Alternative: build an independent experimental kernel from the clean .500 source in a new workspace. Exact .640 source reproduction is no longer a prerequisite. Use this route if the stock configuration cannot provide a safe diagnostic shell, or if required driver/config changes demand a rebuild. Do not split effort into two complete ports now; userspace work is shared, while Candidate B remains a bounded compile investigation.

Evidence: [single Phase 11 log](../logs/AURA_Phase11_ReadOnlyEvidence_20261209T121215Z.txt). Linux checks ran through the existing Debian terminal in VS Code. No phone command, installation, download, compilation, image repack, checkout change or WSL reconfiguration occurred. Kernel decompression/config decoding was in memory only.

## Phase 10 closure

The CSV schema was read first: partition,file,size_bytes,expected_sha256,actual_sha256,verified,operation_count,operation_types. Comparison validated exact schema, unique partition keys, eight required rows, and positive, altered-content and altered-size fixtures before checking images. Each image was freshly SHA-256 hashed and compared to expected_sha256 and size_bytes, rather than merely compared to the CSV's recorded actual hash.

| Existing Debian artifact | Result against authoritative .640 OTA CSV |
|---|---|
| OOS14/boot.img | MATCH |
| OOS14/vbmeta_system.img | MATCH |
| OOS14_GO/dtbo.img | MATCH |
| OOS14_GO/odm_dlkm.img | MATCH |
| OOS14_GO/vbmeta.img | MATCH |
| OOS14_GO/vbmeta_vendor.img | MATCH |
| OOS14_GO/vendor_boot.img | MATCH |
| OOS14_GO/vendor_dlkm.img | MATCH |

Eight matches, zero mismatches, zero unverified among the requested nonzero files. Full hashes and sizes are in the log. Empty placeholders remain invalid and untouched. Matching this manifest closes the extraction correspondence question, not independent OEM certificate pinning or recovery readiness.

Context §33 exists exactly once. Local `git config --local --get-regexp '^remote[.]'` returned origin URLs and fetch mappings for all three checkouts. Kernel origins point to OnePlusOSS/android_kernel_5.10_oneplus_mt6895.git; vendor origin points to OnePlusOSS/android_vendor_mediatek_kernel_modules_mt6895.git and records promisor=true / blob:none. Thus Phase 10's blank remote output must not be treated as proof of absent configuration. Why that earlier capture was blank remains unknown; no repair is needed or attempted and no remote was contacted.

## Candidate A: stock kernel evidence

Fresh boot header read: v4, header size 1,584 bytes, kernel 20,414,992 bytes, ramdisk 1,650,965 bytes, 4,096-byte v4 alignment. Gzip kernel decompresses to 49,040,972 bytes. Embedded IKCFG markers were found and configuration decoded successfully. Earlier verified image analysis establishes LZ4-frame generic ramdisk, v4 vendor_boot with a platform vendor ramdisk plus MT6895 DTB table, and separate 19-entry DTBO. These roles must be retained explicitly in any future packaging design; Android init and vendor ramdisk contents are not a ready Linux init.

Confirmed stock configuration:

- CONFIG_BLK_DEV_INITRD=y; gzip, LZ4 and Zstd initrd decompression; CONFIG_BINFMT_ELF=y.
- PROC_FS, SYSFS, TMPFS, TTY and UNIX98_PTYS enabled.
- **CONFIG_DEVTMPFS is disabled**. Do not make mounting devtmpfs a prerequisite for PID 1. Include a minimal /dev/console (5:1), /dev/null (1:3), /dev/zero (1:5), /dev/tty (5:0) and provide tmpfs/mdev-based discovery later. cpio creation must preserve device node type and major/minor metadata.
- CONFIG_USB_GADGET, CONFIG_CONFIGFS_FS, USB_CONFIGFS_ACM/ECM/RNDIS and related functions enabled. CONFIG_USB_MTU3=m and CONFIG_SERIAL_8250_MT6577=m. Controller/PHY/clocks/regulators, cable roles and module loading still determine whether a usable transport exists.
- CONFIG_MODULES=y, MODVERSIONS=y, MODULE_SIG disabled. Preserve matching stock modules and dependency metadata; never infer .500 binary-module compatibility.
- PRINTK, PSTORE, PSTORE_RAM, PSTORE_CONSOLE enabled. These offer candidate logging mechanisms, not proof that crash logs will be accessible after an experiment. Do not write reserved RAM regions directly.
- SELinux is the default security framework, with development support but bootparam/disable options disabled. Determine early-init policy/enforcement behaviour before assuming a Linux init can load modules or configure USB. Do not assume an enforcing-mode command-line override works.
- Built-in command line includes protected KVM and cgroup settings; CMDLINE_EXTEND=y, FORCE disabled. Preserve/understand bootloader arguments and fixups. No physical UART wiring or functioning console is established.

Conclusion: configuration supports a native static ELF /init and shell in principle. The first shell needs no Debian, graphical environment, Wi-Fi or LLM. For interactivity, choose and validate one real transport: USB ACM (preferred candidate), USB network plus a small authenticated shell service, or an independently verified UART. A configured kernel console is not automatically a reachable console. Gadget setup is future controlled hardware work, not a Phase 11 action.

Minimal driver closure: only modules needed for diagnostic transport and essential power/thermal protection, with their full dependencies and any required firmware. Preserve stock firmware memory reservations even when modem/camera remain unused. Do not bulk-load every vendor module or assume Android vendor init/HAL daemons exist. Wi-Fi's Gen4m/Conninfra/Oplus stack is a later milestone and not a shell prerequisite.

## Candidate B: experimental .500 kernel

Fresh inspection found 15 ARM64 config files, including gki_defconfig, mgk_64_k510_defconfig and k6893v1_64_k510_defconfig. These are real configuration candidates; none is proven the selected CPH2411 product config. The k6893 config targets a different SoC and must not be used as the phone recipe. The recovered .640 embedded configuration is now a useful comparative seed; adapting it to .500 requires reviewing changed/unknown Kconfig symbols and unresolved external modules.

The build config declares LLVM=1, LLVM_IAS=1 and AArch64/ARM32 GNU prefixes. Its commented compiler path names clang-r416183b; the stock embedded config independently identifies Android build 7284624, Clang 12.0.5 based on r416183b, with full Clang LTO. Prefer that compiler as the first historical candidate when later acquisition is authorized. Debian LLVM is a secondary compile-only candidate whose version must be pinned and compatibility measured. Neither is currently installed.

Ordinary Kbuild with ARCH=arm64, LLVM=1 and a separate O= output can be evaluated without Android.mk or a full Android tree. Missing build/build.sh and MediaTek packaging wrappers block reproduction of that integrated vendor route; they do not prove a direct experimental compile impossible. Config reconciliation and external driver dependencies can still cause compile/link failures. Any proposed invocation must be reviewed before a future build; none was executed here.

First compile deliverable: Image/vmlinux, resolved .config, compiler identity and build log; not a phone-ready image. Build DTB/overlays and modules only under an explicit subsequent target/config plan. Vendor /plugin/ overlays need their base DT, bootloader fixups and exact board selection. A compiled Image is not evidence of correct panel, charging or module ABI.

## Minimal userspace

Use a static AArch64 BusyBox providing sh, mount, cat, dmesg, ls, mknod, mdev and basic process tools. Verify ELF machine AArch64 and absence of a dynamic interpreter/host-library dependency. Use an executable /init with a valid interpreter, or a small static PID 1. PID 1 mounts proc/sysfs/tmpfs and devpts as available, creates explicit /dev nodes, prints a unique AURA boot marker, starts a controlling-terminal shell and reaps children. On shell exit retain a rescue shell/wait loop; do not let PID 1 exit or automatically reboot. A simple exec sh as PID 1 is insufficient as a robust design.

Package a newc cpio archive, initially gzip-compressed (confirmed supported), deterministic ownership/modes and a manifest/hash. Keep root RAM-only; no userdata mount, filesystem repair, swap, persistent writes or partition discovery that probes by mounting. Read-only discovery can use /proc, sysfs enumeration and module metadata. Avoid hardware register/sysfs control writes and automatic vendor-service startup.

Minimal Debian ARM64 is stage two: larger dynamic runtime, init system and extra kernel expectations make it unnecessary for first boot. Native ARM64 static binaries can be cross-built on x86_64. QEMU user mode checks ELF execution but cannot boot /init or validate device drivers. QEMU system mode with a separate virt-compatible kernel checks PID 1/archive/console behaviour; it cannot validate the MT6895 kernel or emulate the OnePlus hardware. Both are off-device confidence steps, not CPH2411 boot proof.

## Environment and consolidated installation plan

Fresh Debian snapshot: 7.4 GiB RAM, 6.8 GiB available, 2 GiB swap; C: approximately 127 GiB physically free. The 951 GiB virtual root free figure is not physical capacity. Keep active output on ext4 and begin with conservative build parallelism after measuring memory.

| Purpose | Available now | Missing from inspected PATH/package set; next authorized installation plan |
|---|---|---|
| ARM64 static userspace | make, gcc host, readelf | gcc-aarch64-linux-gnu, binutils-aarch64-linux-gnu, cross libc development/static libraries (verify package dependencies) |
| Kernel | build-essential, bc, bison, flex, libssl-dev, libelf-dev, dwarves/pahole | clang/lld/llvm; libncurses-dev missing; matching historical Android toolchain candidate separately sourced/pinned; ARM32 cross tools only if required |
| Initramfs | cpio, gzip, xz-utils, zstd | ARM64 BusyBox source/package with static build support; lz4 for stock ramdisk inspection |
| Images/DT | python3, dtc, fdtoverlay; existing local parsers | standalone unpack_bootimg, mkbootimg, avbtool absent from PATH; acquire pinned AOSP tools or verified distribution packages later |
| Emulation/rootfs | none of the named tools found | qemu-user, qemu-system-arm (verify AArch64 executable), debootstrap for later Debian; binfmt registration not required for explicit qemu-aarch64 execution |

Use apt simulation/package-version review first in Phase 12, then install only the approved subset. BusyBox host package alone is not an ARM64 static payload. No package was installed or downloaded here. Missing optional tool packages do not block planning or static archive design.

## Proposed isolated workspace (not created)

`/home/sumit/AURA/experiments/phase12/`: manifests/, userspace/src/, userspace/root/, out/initramfs/, out/qemu/, out/kernel500/, candidate-images/, logs/. References point to preserved stock files. Keep experiment source separate; direct every generated kernel file to out/kernel500. Do not build in or repair the vendor checkout. If tooling writes into source despite O=, use a separately authorized full experimental copy; never mutate the preserved original.

## Exact Phase 12 tasks and gates

1. Review/install the minimal ARM64 userspace and QEMU tool subset with version/disk budget; separate compiler acquisition from phone operations.
2. Save recovered stock .config and kernel bytes only into the new experiment area, with provenance/hash; inventory the generic/vendor ramdisk module-loading and init composition without modifying originals. Identify the transport's controller/PHY dependency closure and SELinux implications.
3. Build static BusyBox and a deliberate PID 1; make reproducible newc+gzip initramfs with device nodes. Inspect contents, architecture, permissions and size. No phone command belongs in this build workflow.
4. Run explicit qemu-aarch64 smoke checks; boot the archive under QEMU virt with a suitable separately acquired kernel. Demonstrate boot marker, interactive shell, child reaping, and recovery after shell exit. Keep tests off-device.
5. Produce a packaging design for the stock v4 boot/vendor_boot ramdisk combination, explaining how Android init is replaced, vendor fragments compose, and board DT/firmware dependencies remain intact. Candidate repack only after authorization for that scope. A changed ramdisk invalidates the stock signature even if the kernel is unchanged.
6. If stock config blocks diagnostic transport, perform a bounded independent .500 configuration/compile experiment in the isolated area. First outcome is a buildability report, not stock compatibility or boot approval.
7. Present the inspected artifacts, transport plan, recovery plan and acceptance evidence for a separate physical-device decision. Do not automatically proceed to a boot.

## Blockers by activity and 30-day objective

Offline initramfs development: missing ARM64 toolchain/static payload and QEMU, now known; exact .640 source and active display panel are not blockers. Experimental kernel compilation: compiler/config/dependency closure, including external modules; Android packaging and device unlock are not compile prerequisites. Physical boot: locked AVB, no known OEM signing route, unconfirmed temporary boot, boot handoff/ramdisk composition, observable transport and acceptable recovery. Full hardware: board/panel/touch, Wi-Fi, power/thermal, GPU and userspace driver integration; defer cellular/SMS/VoLTE/camera/GPS and daily-driver claims.

Days 1–7: reproducible static ARM64 archive and QEMU shell. Days 8–14: stock kernel/ramdisk/console dependency closure and independently reviewable candidate packaging design. Days 15–21: optional isolated .500 build if needed; resolve device boot/recovery decision evidence. Days 22–30: physical shell only if separately authorized and gates pass; display/touch, Wi-Fi, basic GUI and lightweight AI are ordered stretch goals after safe native execution. This is a sprint target, not a promise that locked hardware can run an unsigned image.

Remaining safety gates: preserve stock baseline and both existing slots; establish exact accepted boot mechanism, stock restore route for the intended failure class, identity/calibration risk, rollback behaviour, board carveouts and short-duration thermal/power supervision. No bootloader/preloader/firmware replacement, partition or hardware-control operation is authorized by this report. Native execution remains blocked under current device restrictions; offline development can continue independently in the next explicitly authorized phase.
