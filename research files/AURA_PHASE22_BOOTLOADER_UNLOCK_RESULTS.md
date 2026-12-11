# Phase 22 — Bootloader unlock results
Status: PASS for actual unlock and stock Android return.

Unlock ability changed from prior false to live true. The assistant did not toggle OEM unlocking. Standard command confirmed by exact CPH2411 .640 community maintainer: https://github.com/Oneplus-10R/releases . Generic semantics: https://source.android.com/docs/core/architecture/bootloader/locking_unlocking .

First flashing unlock request returned OKAY after5.236s but unlocked remained no. Owner saw Fastboot mode. Exact retained lk.img strings explain volume UP or DOWN confirms; no input automatically exits after5s. lk.img hash68078fa77b16bf0351fa8f6e0d509a2cc5422c548e6bf593a1b03996942ef753 matches retained OTA manifest. This supports a confirmation timeout explanation; control flow was not disassembled.

After owner replied ready, one coordinated retry returned Start unlock flow/OKAY in1.597s. Fastboot then returned unlocked=yes, slot b, product k6895v1_64. No software simulation of physical confirmation was used.

Stock boot/vendor_boot/dtbo/vbmeta freshly rehashed against exact .640 manifest before unlock. Current physical capacities confirmed. No custom boot image, partition flash, erase command or slot change accompanied unlocking. Unlock necessarily changes persistent lock metadata; do not claim the entire device storage stayed unchanged. Factory reset/data loss was authorized. Owner reported initial setup/home screen; completeness of userdata erasure was not audited.

fastboot reboot returned stock Android: CPH2411 .640, flash.locked=0, vbmeta.device_state=unlocked, verifiedbootstate=orange, slot_b, boot_completed=1, SELinux Enforcing. ADB authorized. Hard-brick recovery remains unproven; no critical firmware or identity/calibration partition write was issued.

Evidence: ../logs/AURA_Phase22_StockRecheck_20261209.txt; UnlockRequest, UnlockRetry, ConfirmedUnlocked, PostUnlockAndroid logs; ../logs/AURA_Phase21_LK_UnlockStrings.txt.

