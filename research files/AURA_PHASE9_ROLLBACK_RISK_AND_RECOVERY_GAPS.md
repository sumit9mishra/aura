# Project AURA Phase 9 - Rollback Risk and Recovery Gaps

**Review date:** 8 December 2026  
**Decision:** The OOS14 `.640` OTA is a useful, internally verified stock reference and a previously successful rollback route while Android was usable. It is **not** a complete guaranteed recovery kit.

## What the rollback package identifies

The local package metadata identifies `ota-type=AB`, `product_name=CPH2411`, `pre-device=OP5566L1`, `version_name=CPH2411_14.0.0.640(EX01)`, the matching post-build fingerprint, and `post-security-patch-level=2024-10-05`. Those values agree with the latest saved live ADB baseline from 8 Dec. The payload is 6,481,355,148 bytes; its locally recomputed SHA-256 matches the property/previous report. The Phase 2 analysis records valid payload/metadata signatures under the embedded `otacert` and complete reconstruction of all 42 OTA target records.

The package metadata also has unresolved fields: `ota-id` / `ota_version` is `CPH2411_11.A.88_8880_202209231035`; auxiliary `security_patch` and `security_patch_vendor` say `2088-04-05`; the normal `post-security-patch-level` says `2024-10-05`. This mismatch remains unresolved. It is not, by itself, proof of corruption; preserve it as a provenance caveat.

The recorded download URL is the OnePlus-hosted CPH2411 rollback package. The context says the user previously applied it through Local Install and the phone booted normally. That supports a functioning-Android rollback route. The original outer ZIP is not in the current Windows Recovery inventory, and the embedded certificate was not independently pinned to a separate OnePlus trust anchor.

## Meaning and limits of the rollback flags

| Field | Risk interpretation | What is not proven |
|---|---|---|
| `wipe=1` | Explicit metadata indicating a wipe/data-erasure path; plan for user-data loss. | Exact implementation details of every installer/recovery mode. |
| `POWERWASH=1` | Additional powerwash/wipe marker; reinforces that the package may erase user data. | That a given Local Install attempt always performs the same wipe sequence. |
| `SPL_DOWNGRADE=1` | Downgrade-related marker; raises security-patch downgrade and boot-chain rollback concerns and requires vendor-policy confirmation. | That the flag resets, bypasses, or accurately reports device AVB rollback floors. |
| `post-security-patch-level=2024-10-05` and auxiliary `2088-04-05` | Target patch is identified by the standard post field, but the auxiliary mismatch is unresolved. | Which field is enforced by every package/device component. |
| AVB `rollback_index=0` in extracted metadata | Image metadata values were parsed as zero. | Device-stored rollback floors; whether these images will be accepted after other firmware/bootloader changes. |

No rollback, Local Install, recovery operation, reboot, Fastboot entry or downgrade was run in Phase 9. Do not use this package as a recovery experiment.

## Recovery routes and what has been demonstrated

| Situation | Existing evidence | Status |
|---|---|---|
| Android still boots and Local Install is available | User history records successful use of the CPH2411 rollback OTA to return to `.640`; the current saved ADB baseline later confirmed `.640`. | **Previously demonstrated for that historical state**, potentially data-erasing. Not repeated in Phase 9. |
| Bootloader Fastboot still works | A saved Fastboot variables capture exists, but it is from a different time/slot and does not demonstrate a usable restore procedure after a modified boot. | **Partial observation only.** |
| A/B slot as a rescue path | Fastboot snapshot had slot `a`; later ADB baseline had `_b`; both slots appeared successful at their capture. | **Not a safe plan.** Slot selection and contents are historical and not a full backup. |
| Fastboot/service restore from extracted images | OTA targets reconstruct and match the OTA manifest; there is no tested raw-image flashing sequence, validated service bundle, capacity check for every partition, or proof of signing/rollback acceptance. | **Not established.** |
| No display/no Android/no recovery | No independently validated CPH2411 BROM/download-agent process or authorized-service procedure was established in the reports. | **Unknown; hard-brick recovery is not guaranteed.** |
| Independent user-data recovery | No separate verified user-data backup is documented. The user's earlier statement that the lab phone contains no important personal data is not a backup. | **Missing / unknown.** |
| Identity/calibration recovery | No NVRAM/NVDATA/NVCFG/protect/OTP/persist/proinfo partition dumps or hashes are present in the current Windows recovery inventory. | **Missing.** These contain sensitive data and must not be shared publicly. |

The existing package is an update-engine A/B OTA payload, not a full physical-device image. Its 42 targets exclude userdata and several device-specific identity/calibration partitions, and include no `super.img`, standalone `recovery.img`, or `init_boot.img`. Integrity of those targets does not make the set a service recovery bundle.

## Readiness gates

| Future boot/recovery gate | Status | Basis |
|---|---|---|
| Exact `.640` package identity and payload bytes | **VERIFIED internally** | CPH2411 metadata and recomputed payload hash match saved records. |
| OTA target reconstruction | **VERIFIED previously; presence/size rechecked** | 42/42 target files exist at expected sizes; Phase 2 full hash record says all 42 matched. |
| Boot/vbmeta integrity | **PARTIALLY VERIFIED** | Selected images rehashed; embedded AVB chain internally verifies. OEM root pin and device floors unknown. |
| DTB/DTBO board selection | **UNKNOWN / PARTIAL** | Generic MT6895 DTB and candidates 00/04/08 known; active base/overlay/panel unknown. |
| Full partition map and per-partition capacities | **PARTIAL** | Text aliases plus selected historical Fastboot sizes; no current complete capacity map or partition dumps. |
| Current slot and persistent rollback state | **PARTIAL / UNKNOWN** | Latest saved ADB says `_b`; older Fastboot says `a`; rollback floors unknown. |
| Official stock restore after custom boot failure | **UNKNOWN** | Prior Local Install rollback only works as a demonstrated route while the OS/install path was usable. |
| Independent user-data and identity backup | **MISSING** | No verified backup artifacts in this inventory. |
| Display/thermal/charging safety under native Linux | **UNKNOWN** | No native Linux boot or validated safe thermal/charger control path. |
| `.640` kernel source/module compatibility | **MISSING** | Exact source revision and `.640` build manifest not found; local source is `.500`. |

## Conclusion

**Reference set:** yes, for offline package and boot-chain analysis.  
**Complete guaranteed recovery kit:** no.  
**Future boot-chain design discussion:** enough for non-executable format/AVB planning, not for selecting or testing an image.  
**Recovery after a custom boot failure:** not guaranteed, especially if Android, recovery and Fastboot are unavailable.

Keep the bootloader locked. Before any future custom-image decision, require a separately verified stock restore path that covers the relevant failure state, external confirmation of vendor/service recovery options, accurate current slot/partition evidence, data/identity-backup decisions, source/DT compatibility, and an explicit user decision. No device experiment is authorized by this report.

