# AURA engineering session rules

Before beginning work, read `AURA_CURRENT_STATE.md`, then locate the latest verified evidence named there. Preserve completed milestone history and keep historical phase numbers and paths intact; folder numbering does not reset project progress.

When reporting results, distinguish host tests, user-mode emulation, full-system QEMU, Android-hosted execution, and independent physical Linux boot. Never describe Android/Termux/PRoot/chroot as native Linux.

After substantial work, update `AURA_CURRENT_STATE.md`, the specific evidence report, and `research files2/00_Master_Control/RESUME_STATE.md`. Maintain task owners, dependencies, and blockers in `AURA_PENDING_TASKS.md`.

Do not repeat completed investigations unless changed inputs or new evidence require it. Preserve original firmware, archives, repository history, and previous accepted artifacts. Do not stage the full workspace: review a file allowlist, scan for secrets and identifiers, inspect staged changes, and publish only reviewed distributable source.

Phone access is read-only unless a separate explicit device-action decision is recorded. Never unlock, reboot, flash, wipe, change slots, root, alter hardware controls, or boot an experimental image based on host authorization alone. Do not use broker/live trading or unauthorized security testing. Do not access credentials or unrelated personal data.

Cloud work must use an existing authorized environment, record source/tool hashes and actual results, use bounded runtimes, and check spend before provisioning. Do not interfere with an active owner-controlled Cloud Shell. AI output is advisory; deterministic checks decide acceptance.
