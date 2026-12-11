# Phase 26 — Display/touch results
Status: PARTIAL stock inventory; native NOT TESTED.

Fresh post-unlock Android exposes DRM card0, card0-DSI-1, card0-DP-1 and card0-Writeback-1. Reading DSI status/modes and /proc/devinfo/lcd, tp and touchpanel/ic_info is denied to shell. Unlocked bootloader does not grant root or remove SELinux.

Loaded modules include S3910 and both21861 BOE NT37701A/Tianma ILI7838A alternatives. Multiple candidates being loaded does not identify the bound panel or touch device. No configuration chosen, no DTBO changed, no native display/input test.

Evidence: ../logs/AURA_Phase26_27_StockInventory_20261209.txt and ../logs/AURA_Phase27_LoadedModules_20261209.txt. One compound command had Windows/Android quoting errors; the module query was corrected using host-side filtering. Preserve failures; rely on corrected log for module findings.

