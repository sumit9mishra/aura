# Phase 23 — Physical boot path experiment
Status: PARTIAL for boot-path investigation; AURA physical boot NOT TESTED.

After confirmed unlock and healthy stock Android, attempted nonpersistent boot with exact unmodified OTA boot.img, SHA25669931961678021f329d91e7dfaaf10695fe25a2c6e9e9fc7bb494538a03de3ea. Fastboot downloaded65536KB successfully, then Booting FAILED(remote: unknown command). This is live evidence that the standard boot command is unavailable on the observed k6895v1_64_c0edacf_202409300352 bootloader. It is not a kernel failure. Download success does not establish image execution.

Issued fastboot reboot; final ADB .640/unlocked/orange/slot_b/boot_completed=1. No flash/erase/slot command. RAM download only for the stock-image experiment. No AURA kernel/PID1 execution on phone.

Next possible physical route: controlled modification of boot_b with a validated restore workflow using the exact stock boot_b artifact. No such write was performed. First implement/test bounded native startup, fail-closed thermal handling and credible abort independent of USB; evaluate SELinux and vendor ramdisk precedence. Stock v0.3 remains unsuitable for unattended boot. Retain stock vendor_boot, DTBO, vbmeta and unrelated firmware. Unlocked state removes the former locked-AVB eligibility blocker; absence of OEM signing alone is not proof of rejection while unlocked. Actual modified-image acceptance remains untested.

Evidence: ../logs/AURA_Phase23_VerifiedStockTempBoot_20261209.txt; ReturnFromStockBootProbe and FinalAndroid logs.

