# v0.5.2 proposal notes

Input: laptop v0.5.1 ZIP SHA-256 `14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b`.

This directory is an isolated proposal copy. It does not change `candidate-v0.5.1/` or the original archives. See `../IMPLEMENTATION_RECONCILIATION.md` and `../CPH2411_NATIVE_BOOT_BLOCKERS.md` for the design and remaining limits.

The source has not been compiled. The laptop lacks GCC, AArch64 GCC, and QEMU, and the owner's Cloud Shell is active with a separate v0.5.1 test. Do not run this proposed code on the phone. Required acceptance is `bash scripts/cloudshell_acceptance.sh` in a fresh Linux environment; expected full-system QEMU case count is eight.

Important limits: the deadline is monotonic and includes initialization, but it cannot preempt a kernel call that does not return. The thermal read-window is not a sensor-origin timestamp. Production CPH2411 thermal policy stays disabled. USB uses generic synthetic tests only. Battery cutoffs and exact hardware IDs are not guessed.
