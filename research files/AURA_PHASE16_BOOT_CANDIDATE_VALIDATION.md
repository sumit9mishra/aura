# AURA Phase 16.1 — Boot Candidate Validation

**Date:** 9 December 2026  
**Artifact:** `phase15-delivery/initramfs-v0.3/aura-cph2411-oos14-640-boot-v0.3.img`  
**Disposition:** PASS for offline structural/integrity checks; NOT approved for physical boot.

Raw evidence: [`../logs/AURA_Phase16_1_CandidateValidation_20261209.txt`](../logs/AURA_Phase16_1_CandidateValidation_20261209.txt); original Phase 15 construction evidence: [`../logs/AURA_Phase15_BootCandidate_20261209.txt`](../logs/AURA_Phase15_BootCandidate_20261209.txt).

## Independently verified

- SHA-256 of the delivered candidate: `1b99d20ce489053e0edb30c74c29feef732889c6e903bfddf7fa577b6fb72ba4` (expected value matched).
- AOSP `unpack_bootimg.py` parses Android boot magic, header v4, 4096-byte page, kernel 20,414,992 bytes, ramdisk 3,199,288 bytes, OS version 12.0.0, patch 2024-10, and signature size 0.
- Candidate length 23,625,728 bytes, divisible by 4096, and below the retained 67,108,864-byte stock OTA `boot.img` target length. The latter is only a reference bound; physical partition size was not read from the handset.
- Extracted kernel SHA-256 `ddac43b45912f4a5b8e3a205b2cb46b159bd8d5d7126172f01404dc7774e1c1f`, matching the exact retained `.640` stock kernel component.
- Extracted ramdisk SHA-256 `62b9dcb9a8ae37c8732a50a86dff98e6ebe9960a62bbabd624c8c257991c0655`, matching the delivered legacy-LZ4 v0.3 ramdisk. The LZ4 test and round-trip passed; decoded CPIO SHA-256 matches the delivered uncompressed CPIO (`0500ee59...f8177`). Deterministic gzip CPIO hash is `f1054440...bdb3046`.
- CPIO inventory includes the AURA init and diagnostic, thermal and USB helper paths. The boot v4 image carries the generic AURA initramfs. The original vendor ramdisk remains separate in stock `vendor_boot`; the stock vendor_boot and DTBO are not included in or modified by this candidate.
- Signature length is zero. The stock GKI signature was not reused. There is no OEM signature or AVB authorization for modified ramdisk content.

## What this pass does not establish

No physical partition capacity read, AVB chain decision by the actual LK, kernel/initramfs handoff, Device Tree selection, vendor ramdisk precedence, SELinux policy compatibility, thermal guard operation, display/console, UDC probe or USB communication was tested on hardware. AOSP parser success and generic ARM64 QEMU acceptance do not establish OnePlus boot compatibility. Candidate remains offline-only.

## Phase 16.2 Fastboot addendum — 9 December 2026

The live read-only Fastboot alias query `partition-size:boot` returned blank. The historical same-device Fastboot capture in [`../Recovery/fastboot-vars.txt`](../Recovery/fastboot-vars.txt) reports `boot_a` and `boot_b` each as raw `0x4000000` (67,108,864-byte) partitions. Thus the 23,625,728-byte candidate is below that historical capacity value, but the candidate's current target-partition capacity was not freshly returned by the alias query. `max-download-size=0x4000000` is only a transfer limit and is not used as capacity evidence. This size comparison does not resolve the locked-AVB signature failure, bootloader eligibility, or recovery blockers.

## 2026-12-11 independent offline refresh

The original Phase15 v0.3 candidate was rehashed: SHA-256 `1b99d20ce489053e0edb30c74c29feef732889c6e903bfddf7fa577b6fb72ba4`, matching the prior expected value. Independent parsing confirmed Android boot header v4, 1584-byte header, 4096-byte alignment, 23,625,728-byte image, 20,414,992-byte kernel, and 3,199,288-byte ramdisk. The kernel hash matches the exact retained stock `.640` boot kernel. The ramdisk hash matches the preserved v0.3 LZ4 file. It is below the retained 64-MiB OTA boot image length, which is a reference bound, not a current live capacity read. Candidate `signature_size=0`; stock boot's field is 4096. OEM/AVB acceptance remains unproven.

The embedded newc archive was parsed rather than relying only on its file list. `/init` is a 714,624-byte static AArch64 ELF, SHA-256 `beb345db975456e13a77a6c371e7380fbc7b2a9f4f3351ea12cfa2666eb1fcf7`. The preserved corresponding C source starts and restarts an interactive root `/bin/sh` on an available console. It does not configure a USB gadget and reports thermal state unknown. The USB helper's default path is read-only; its separate module-activation path is not a gadget-binding implementation. Do not boot this candidate.

Six exact `.640` stock artifacts (`boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vbmeta_system`, `vbmeta_vendor`) rehashed against `partition_manifest.csv` with all matches. This improves integrity confidence only; it does not validate AVB acceptance, vendor ramdisk merge, SELinux, thermal operation, USB runtime, or a recovery procedure. See `../logs/AURA_NativeBoot_OfflineGateRefresh_20261211T2255IST.txt`.

**Disposition stays NO-GO for physical boot.** Current handset is unlocked/orange (read-only ADB); this supersedes older locked/green status written in Phase16. The exact-device Fastboot `boot` command previously returned `remote: unknown command`, and a service/hard-brick restore is unverified. The next candidate must remove the root console shell and prove diagnostic transport and safety gates before any physical action.
