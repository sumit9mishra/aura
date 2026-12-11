# Phase 3 - Laptop Build Feasibility

**Reviewed:** 8 December 2026  
**Host:** Windows 10 laptop with Debian 13.5 on WSL2, last reported as Ryzen 5 5500U (6 cores / 12 threads), 16 GB RAM and about 145 GB free storage.  
**Evidence limitation:** These hardware numbers are user-provided/last-known, not independently checked today. WSL and Windows WMI inventory calls returned Wsl/E_ACCESSDENIED / access denied. No elevated retry, package install or build was attempted.

## Decision

The laptop is a plausible host for a **bounded ARM64 kernel-only build** after exact source, configuration and toolchain inputs are established. That is a feasibility inference, not a demonstrated build. Six CPU cores are adequate for a controlled build; 16 GB RAM may require limiting parallel jobs and avoiding concurrent workloads. The current WSL denial and missing build inputs prevent a build-readiness claim today.

A full Android platform build is not a realistic target on this laptop's last-known storage and RAM. AOSP's current build requirements specify 400 GB free storage and 64 GB RAM minimum. This is a comparison point, not a requirement for a kernel-only Linux port.

## Resource assessment

| Resource | Last-known value | Impact |
|---|---:|---|
| CPU | Ryzen 5 5500U, 6 cores / 12 threads | Can cross-compile ARM64; job count should be controlled to reduce memory and thermal pressure |
| RAM | 16 GB | Likely workable for a kernel build with conservative parallelism, but peak use is not measured and vendor build systems may need more |
| Free storage | About 145 GB | User-reported estimate; exact current WSL virtual disk and Windows free space are unknown. Do not reserve or consume this space until rechecked |
| GPU | AMD integrated | Not material to ordinary kernel cross-compilation; useful only for later local model runtime experiments |
| OS/build environment | Debian WSL2 was previously recorded | Current distribution state and tool versions could not be queried because WSL returned access denied |

## Candidate workloads

| Workload | Feasibility | Limits |
|---|---|---|
| Read-only source inventory and static source analysis | Feasible once WSL access returns | No source edits or checkout repair |
| OnePlus Android kernel reference build | **Conditional** | Requires a valid OnePlus branch-specific recipe, exact config, toolchain, external dependencies and storage measurement |
| Native Linux kernel/DT development | **Conditional and incremental** | Likely compiles within laptop class, but support work and repeated kernel builds need memory/disk checks; no CPH2411 board config is established |
| Full AOSP platform build | Not practical on last-known host | AOSP's 400 GB / 64 GB minimum exceeds reported 145 GB / 16 GB |
| Local 1.7B-4B quantized model inference | Potentially later, not part of kernel build | RAM split, context length, runtime, thermal behavior and mobile GPU/NPU support need separate measurement |

No build time, peak memory, output size or exact free-space figure has been measured for the OnePlus tree. Avoid using generic estimates as commitments. The current OOS14 OTA and extracted targets already occupy substantial storage, so first inventory each filesystem and only then set an output quota.

## WSL filesystem placement

Keep active kernel source and build output in the Debian Linux filesystem, such as /home/sumit/AURA, rather than building under /mnt/c; Microsoft notes that Linux-tool workloads perform better in the WSL filesystem. Keep preserved source checkouts separate from output directories. Store final logs and small reports under C:/AURA; copy validated build artifacts out only if needed.

The existing incomplete vendor-module checkout must remain untouched. Any later experiment should use a separate output tree and must not reset, clean, restore or overwrite the vendor source.

## Readiness gates

The laptop can move to a kernel-build approval request only after:

- WSL access works and current RAM, CPU count and free space are recorded.
- Kernel and vendor-module repository state is read and preserved.
- Build system, defconfig/config, toolchain version, external dependencies and DTB target are proven from the OnePlus branch.
- OOS14.500 source versus OOS14.640 target differences are resolved or explicitly bounded.
- The user approves package installation if needed and approves the build itself.

Until then, the accurate status is **hardware capacity plausible; build environment and inputs unverified**.

## Sources

- [AOSP host build requirements](https://source.android.com/docs/setup/start/requirements) (400 GB free and 64 GB RAM minimum for current AOSP builds)
- [Linux kernel LLVM cross-compilation](https://docs.kernel.org/kbuild/llvm.html)
- [Linux kernel build tool requirements](https://docs.kernel.org/process/changes.html)
- [Microsoft: WSL filesystem performance guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems)
- [Kernel source assessment](AURA_PHASE3_KERNEL_SOURCE_ASSESSMENT.md)
- [Build input gap analysis](AURA_PHASE3_BUILD_INPUT_GAP_ANALYSIS.md)
