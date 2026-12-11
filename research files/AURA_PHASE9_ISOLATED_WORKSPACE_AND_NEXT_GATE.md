# Project AURA Phase 9 - Isolated Workspace and Next Gate

**Status:** Planning only. No directory was created, no files were copied, and no build was recommended or run.

## Existing inputs and blockers

| Input | Available evidence | Limitation |
|---|---|---|
| CPH2411 OOS14 `.640` OTA | `C:\AURA\Recovery\payload.bin`, metadata, Phase 2 manifest and reconstructed images; payload and selected boot images rehashed in Phase 9 | Not a full-device backup or service restore kit; external certificate pin not done. |
| `.640` boot image / DTBO facts | `boot`, `vendor_boot`, `dtbo`, vbmeta images and Phase 4 parser/report | Active DTBO, exact base DTS, panel/touch pairing, device rollback floors unknown. |
| Kernel source | Phase 7 last recorded clean local tree at `/home/sumit/AURA/kernel/oneplus-10r-u14`, `.500` commit `6cb69107b8155aa2de3bbfc262a73d4fef61a5d4` | `.640` source identity/delta unverified. Phase 9 could not re-inventory WSL. |
| Vendor modules | Phase 7 last recorded `oneplus-vendor-mtk-u14` checkout with 9,812 status entries | Must remain untouched; completeness and `.640` match are unverified. |
| Product configuration / defconfig / toolchain | No exact CPH2411 product manifest, selected defconfig, compiler pin or complete packaging flow found through Phase 8 | Required before a reproducible build can be planned. |
| Host capacity | Historical WSL inventory only | Recheck physical and WSL storage/RAM before any later workspace plan is approved. |

Phase 9 attempted a single read-only file listing of `/home/sumit/AURA/Recovery` through WSL. It returned `Wsl/E_ACCESSDENIED`; no retry or repair was attempted. The older `OOS14/` and `OOS14_GO/` trees described in prior notes therefore remain unverified in Phase 9.

## Proposed layout if later approved

Use a new, separate WSL ext4 workspace, away from both existing source checkouts and `/mnt/c/AURA/Recovery`, for example:

```text
/home/sumit/AURA-work/phase10-cph2411-u14-<manifest-id>/
  provenance/       input manifest, source pins, licenses, hashes, audit log
  source/kernel/    separately obtained, pinned source snapshot
  source/device/    matching product/device configuration snapshot
  source/modules/   matching module inputs, only if complete and required
  toolchain/        separately pinned compiler/linker/tool utilities
  build-out/        generated object files and kernel/DT artifacts only
  packaging/        scripts and derived images, with a provenance manifest
  logs/             bounded build logs and verification output
```

The tree is only a proposal. Do not create it or copy the existing `.500` checkout into it during Phase 9. Use immutable source inputs after their exact provenance is verified; keep source, compiler, generated output and packaging artifacts separate. Treat `C:\AURA\Recovery` as a read-only evidence source. Do not combine images from `Firmware`, `Firmware2`, and the `.640` OTA.

## Proposed bounds and preservation rules

- Re-measure host RAM and physical C: free space plus WSL virtual-disk capacity first; the saved 2026 inventory is historical and virtual free space is not additional physical capacity.
- Initial workspace budget proposal: at most 40 GiB total, split roughly 25 GiB for pinned inputs/toolchain and 15 GiB for output/logs. If exact required inputs exceed the cap, stop and obtain a new reviewed budget instead of deleting or extending storage automatically.
- Initial concurrency proposal: at most two compile jobs and a 4 GiB build memory ceiling, adjusted downward if fresh host measurements show less safe headroom. Do not run full Android platform compilation under this proposal.
- Keep output and packaging directories distinct from sources. Record exact source URLs/commits, config hashes, toolchain version hashes, input image hashes, generated image hashes and command logs in `provenance/`.
- Do not use automatic cleanup. Retain outputs and logs until reviewed; deletion/cleanup requires explicit approval.
- Keep proprietary firmware and device identity/calibration data out of source control. The latter is not present and should not be copied into this workspace without separate privacy and safety review.
- Do not expose the phone to this workspace. No ADB, Fastboot, recovery, unlock, flash, slot change, or boot command is part of source/build isolation.

## Required gates before any workspace creation or build

1. Verify an exact CPH2411 OOS14 `.640` source revision or documented source compatibility boundary; the `.500` commit is not sufficient.
2. Obtain a manifest pinning the CPH2411/OP5566L1 product files, defconfig/config overlays, compiler/linker, base DTS/DTB, project-21862 DTBO and panel/touch variant, module ABI/source, and packaging scripts.
3. Resolve package metadata inconsistency and independently establish vendor package/source provenance where possible.
4. Establish realistic restore/service options and make an explicit data/identity-backup decision. Current artifacts do not guarantee recovery after a failed custom boot.
5. Re-inventory current hardware/software only using approved read-only methods; the saved ADB baseline is historical.
6. Obtain explicit approval before acquiring/downloading source or tools, creating/copying workspace files, installing dependencies, building, packaging, deleting outputs, or interacting with the phone. Each device-changing step requires its own separate decision.

## Next safest milestone

Close the artifact-provenance gap without touching the phone: when the already-open Debian session is available through an authorized read-only route, inventory the existing WSL recovery/source paths and compare them to the Phase 2 manifest. The current Windows-side audit already confirms the `.640` payload and the selected boot-chain hashes, but cannot verify the separate WSL extraction set. Then locate a complete already-held `.640` source/build manifest. If it is absent, retain source provenance as an external blocker. **Do not build or create the proposed workspace until the source and product configuration gates close and the user separately approves that work.**

