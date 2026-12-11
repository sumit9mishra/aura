# Project AURA Phase 10 — Debian-side Artifact Inventory

**Inspection date:** 9 December 2026  
**Environment capture:** 2026-12-09 10:54:56 UTC (16:24:56 Asia/Kolkata)  
**Status:** Linux-side inventory completed through the existing Debian terminal in VS Code. No phone or repository content was changed.

## Objective and method

This read-only inventory resolves whether the previously reported Linux-side OOS14 and OOS14_GO trees still exist and records the accessible recovery/source artifacts. The active shell identified itself as Debian GNU/Linux 13 (trixie), WSL_DISTRO_NAME=Debian, user sumit, current directory /mnt/c/AURA, on kernel 6.18.58.1-microsoft-standard-WSL2. The Linux home tree under /home/sumit/AURA is on the WSL Linux filesystem and is distinct from the Windows-mounted /mnt/c/AURA project tree.

Commands used included pwd, id -un, reading /etc/os-release and WSL_DISTRO_NAME, uname -a, stat, find with path/type/size/time output, file --brief --mime-type, sha256sum, sha256sum -c, and local Git metadata commands. Git status used GIT_OPTIONAL_LOCKS=0. No remote was contacted. The complete bounded output and one failed comparison attempt are retained in [the Phase 10 evidence log](../logs/AURA_Phase10_DebianArtifactInventory_20261209_1054.txt).

No ADB, Fastboot, recovery, bootloader, partition, build, extraction, installation, download, WSL repair, or hardware-control command was run.

## Confirmed path observations

| Path | Result | Observed metadata |
|---|---|---|
| /home/sumit/AURA | Present and accessible | Directory, mode 755; root children include patches, rootfs, device-tree, Recovery, kernel, logs, tools, firmware |
| /home/sumit/AURA/Recovery | Present and accessible | Directory, mode 755; 34 files, total reported tree size 197,568,744 bytes |
| /home/sumit/AURA/kernel | Present and accessible | Directory, mode 755; contains oneplus-mt6895, oneplus-10r-u14, and oneplus-vendor-mtk-u14 |
| /home/sumit/AURA/Recovery/OOS14 | Present and accessible | Eight files; most are zero-byte image placeholders |
| /home/sumit/AURA/Recovery/OOS14_GO | Present and accessible | Six nonzero images and a 704-byte SHA256SUMS.txt |
| /mnt/c/AURA | Present and accessible | Directory, mode 777, mounted Windows project tree |
| /mnt/c/AURA/Recovery | Present and accessible | Directory, mode 777, Windows-visible recovery evidence |

The OOS14 and OOS14_GO directories are Linux-side paths under /home/sumit/AURA/Recovery. Their presence does not contradict the Phase 9 finding that directories with those names were absent from the Windows-visible C:\AURA\Recovery tree.

## Recovery tree inventory

| Subtree | Entries | Inventory finding |
|---|---:|---|
| OOS14 | 8 files | boot.img and vbmeta_system.img are nonzero; six other image files are zero bytes |
| OOS14_GO | 7 files | Six nonzero image files plus SHA256SUMS.txt |
| dtbo_overlays | 19 files | overlay_00.dtb through overlay_18.dtb; file reports application/octet-stream |
| Total | 34 files | Full names, byte sizes, and modification timestamps are recorded in the evidence log |

All listed Recovery entries were accessible during the find traversal. The OOS14 and OOS14_GO artifacts have timestamps from 6 December 2026. File-type results and fresh SHA-256 values for each .img are in the firmware reconciliation report and evidence log.

## Other Linux-side project directories

At the inspected depth (three levels), device-tree, rootfs, patches, and firmware contained no entries. The tools tree contains /home/sumit/AURA/tools/payload-dumper/venv, including its existing virtual-environment metadata; no package or tool was installed or run. The existing logs tree contains:

- 10r-dts-inspection.txt
- vendor-build-investigation.txt
- overlay_00.dts
- overlay_04.dts
- overlay_08.dts

The first two are existing investigation notes, not Phase 10 build outputs. The three DTS overlay dumps are text; their search excerpts mention the MT6895 project-support values including 0x5566. Those hits do not identify the phone's active overlay or establish a firmware release by themselves.

## Results

### Confirmed facts

- Debian WSL access succeeded through the user-opened VS Code terminal. The named Linux project and Recovery directories were readable.
- Both OOS14 and OOS14_GO exist on the Linux filesystem. OOS14 is incomplete: six of its eight image files are zero bytes. OOS14_GO contains a small, internally checksummed subset of images, not a full device image set.
- The Windows-mounted OOS14 .640 OTA and its metadata were readable from /mnt/c/AURA/Recovery without extraction. The exact file-level reconciliation is documented separately.
- The two known OOS14 source checkouts and the additional Ace Race checkout were accessible for read-only Git inspection. Their current identities and status are documented in the kernel provenance report.

### Evidence-supported interpretation

OOS14 and OOS14_GO appear to be complementary or overlapping extraction directories: the OOS14_GO checksum record names boot.img and vbmeta_system.img in its sibling OOS14 directory, alongside six files in OOS14_GO. The matching internal checksum results prove consistency with that local checksum file only; they do not independently prove that the files came from the .640 OTA.

### Unknowns

- The original extraction command, source package, extraction date, and intended meaning of the OOS14 versus OOS14_GO names are not established by the files inspected.
- Whether any nonzero Linux-side image is byte-for-byte identical to the .640 OTA manifest target was not established in Phase 10. The direct comparison attempt failed and was stopped; see the reconciliation report.
- No complete stock restore set or tested recovery kit was discovered.

## Access limitations and preservation

No path in the current Debian session returned an access-denied error. The previous Phase 9 Wsl/E_ACCESSDENIED result remains a historical failure from a different access route; it is not evidence that these Linux-side paths are missing. The Windows and Linux project trees were not copied, renamed, or reorganized. Existing firmware, logs, source trees, and Git state were left untouched.

## Next safe gate

Resolve the interrupted .640 manifest hash comparison and the source-remote metadata discrepancy using a reviewed, read-only method. Keep the vendor-module checkout untouched and retain the existing no-build/no-device-change gates.
