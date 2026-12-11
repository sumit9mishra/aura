# Phase 21 — Owner intervention
Status: completed for unlock confirmation; Android setup may remain user work.

| Action | Why | Exact step | Mandatory | Result |
|---|---|---|---|---|
| Physical unlock confirmation | Bootloader has five-second confirmation window | Owner pressed volume key during the coordinated unlock request | Yes for unlocking | Completed; unlocked=yes verified |
| Finish stock setup if still displayed | Verify usable stock UI after unlock | Follow Android setup; enable USB debugging and approve laptop only if asked | For subsequent ADB diagnostics if authorization lost | ADB is already authorized and boot_completed=1 |
| Windows elevation / sudo / OEM switch | Access already sufficient | None currently | No | No further owner action required for these |

Owner reported Orange state after assistant-triggered reboot. Explained this is the expected unlocked warning. Final ADB confirms stock Android .640, orange, unlocked, slot_b, boot completed. No further phone reboot is queued. Do not relock a modified or unverified boot chain.

