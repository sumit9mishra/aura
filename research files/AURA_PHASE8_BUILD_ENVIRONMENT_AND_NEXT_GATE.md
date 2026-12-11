# Project AURA Phase 8 - Build Environment and Next Gate

**Target:** CPH2411 / OP5566L1, MT6895, OxygenOS 14 `.640`  
**Decision:** Not ready for a reproducible kernel build.

## Preserved local build evidence

Phase 7's active WSL inventory found the target kernel checkout at `/home/sumit/AURA/kernel/oneplus-10r-u14`, on branch `oneplus/mt6895_u_14.0.0_10r`, clean at `.500` commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4`. It also records:

- Existing kernel integration files include `Android.mk`, `kenv.mk`, `scripts/gen_build_config.py`, and `ext_modules.list`, with some MT6895/Oplus DTS content.
- The target checkout does not establish `build/build.sh`, `build/build_abi.sh`, the exact CPH2411 product tree, a selected defconfig/config overlays, or the referenced Android/MediaTek DTB/DTBO packaging makefiles and product variables.
- Captured `build.config.mtk.aarch64` declares `LLVM=1` and `LLVM_IAS=1`. The inventory found GCC 14.2, GNU make 4.4.1, and DTC 1.7.2, but no Clang, LLD, required LLVM utilities, AArch64 GNU cross compiler, or ARM32 compatibility tools in PATH. No exact matching compiler release is recorded.
- The separate OnePlus Ace Race ColorOS 12.1 kernel tree is comparison material, not a CPH2411 OOS14 `.640` product tree.
- The incomplete vendor-module checkout has 9,812 recorded status entries. It must remain untouched and is not evidence of a complete `.640` module build input.

See `research files/AURA_PHASE7_PRODUCT_BUILD_INPUT_DISCOVERY.md`, `research files/AURA_PHASE7_BUILD_READINESS_DECISION.md`, and `research files/AURA_PHASE7_LOCAL_GIT_PROVENANCE_AND_REFS.md` for bounded inventories and limitations.

## Public documentation result

The public OnePlusOSS MT6895 kernel repository page establishes that a public Android kernel repository exists, but its inspected default branch is Ace Race ColorOS 12.1, not a visible CPH2411 `.640` pin: [OnePlusOSS MT6895 repository](https://github.com/OnePlusOSS/android_kernel_5.10_oneplus_mt6895). The public [OnePlusOSS kernel_manifest](https://github.com/OnePlusOSS/kernel_manifest) page shows current manifests for newer platforms; the inspected page did not identify a CPH2411 `.640` manifest. No exact public build recipe was found that names a CPH2411 `.640` product, config, toolchain version, DTB/DTBO selection, and packaging invocation.

The community [Oneplus-10R LineageOS instructions](https://github.com/Oneplus-10R/releases) require Android 14 `.640` firmware and an unlocked bootloader for that Android ROM, and describe boot/dtbo/vendor_boot image flashing. This is community Android ROM support only. It is not a native Linux path or a reproducible stock-kernel build guide; no images were downloaded.

## Build readiness matrix

| Dependency | Status | Impact |
|---|---|---|
| `.640` source revision and delta from `.500` | **MISSING** | Source compatibility cannot be established. |
| Exact CPH2411 product/device configuration | **MISSING** | No proven target values to drive the kernel integration flow. |
| Defconfig and product overlays | **MISSING** | Kernel configuration cannot be reproduced. |
| Compiler/linker release | **MISSING** | LLVM mode is declared, but matching toolchain provenance is absent. |
| Android/MediaTek product/build files | **PARTIALLY VERIFIED** | Kernel-side scaffolding exists; product/platform inputs and referenced packaging files remain unverified. |
| Base DTS/DTB and project-21862 DTBO selection | **UNKNOWN / PARTIAL** | Stock image candidates are known, but product selection is not. |
| Vendor module source/config/ABI alignment | **MISSING** | The preserved incomplete checkout cannot prove `.640` module compatibility. |
| Packaging parameters / output identity | **MISSING** | No supported exact image packaging recipe is established. |
| Standalone kernel build support | **UNSUPPORTED BY CURRENT EVIDENCE** | The available tree relies on Android/MediaTek integration inputs. A smaller supported environment has not been proven. |
| Whether a full Android tree is mandatory | **UNKNOWN** | Existing evidence is insufficient to decide. |

## Earliest safe technical milestone

The earliest achievable milestone is **source-provenance closure**, not a build or phone boot: find and verify an already-held manifest or source release record that ties CPH2411 OOS14 `.640` to (1) exact kernel repository commit, (2) product makefile and defconfig/overlays, (3) compiler/linker release, (4) base DTS/DTB, (5) selected project-21862 DTBO and panel/touch variant, (6) module inputs/ABI, and (7) packaging scripts and image parameters.

At present that manifest is not identified. The next research pass should inspect only any already-held local/offline source-release records and compare them against the preserved OTA facts. If those records are absent, record source provenance as an external blocker rather than filling gaps by inference. This phase does not authorize downloads, builds, source changes, or device interaction.

After source provenance closes, a separate host-only reproducibility and image-verification gate would still be required before any future device-change decision. Bootloader unlock, flashing, image boot, partition changes, and hardware-control writes remain outside this phase.

