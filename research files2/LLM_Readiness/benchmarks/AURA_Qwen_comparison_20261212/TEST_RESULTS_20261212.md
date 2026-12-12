# AURA Qwen comparison harness — host validation

Date: 2026-12-12. This is host-side harness testing only; no model inference or phone benchmark ran in this session.

The supplied archive was preserved at `C:\AURA\AURA-Qwen-comparison.zip` and extracted into this isolated directory. The extracted copy was corrected to verify the baseline model's expected SHA-256 as well as its byte size. The baseline hash is `9acfc1e001311f34b4252001b626f2e466d592a42065f66571bff3790d4e1b14`; the Qwen3-4B expected hash remains `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.

Host Python 3.13.5: `py_compile` passed; 8/8 unittest cases passed in 0.662 seconds. Tests cover thermal stop conditions, memory stop condition, subprocess timeout/failure, generation-speed parsing, and exact baseline hash verification. The `/proc` memory reader was mocked in host tests; this does not test Android thermal APIs or memory behavior.

Read-only phone preflight identified the intended CPH2411 on OOS14 `.640`, Android boot complete, slot `_b`, SELinux Enforcing, battery 100% / Full, and 7,348,584 kB available memory. `/data` had 206,713,296 kB free. The 0.6B model was found and its on-phone SHA-256 matched. The 4B model was absent; the model folder contained 0.6B and 1.7B only. The phone had no default network route or DNS, so the 4B download and physical comparison did not start. The thermal service status was 0, but its cached and separately labeled current HAL values differed; neither is treated as a native safety limit.

The official Qwen model card lists Q4_K_M at approximately 2.5 GB: [Qwen3-4B-GGUF](https://huggingface.co/Qwen/Qwen3-4B-GGUF). The only permitted download endpoint for this task remains the exact upstream file URL recorded in `START-HERE.txt`; verify the supplied SHA before renaming or use.

The benchmark still requires a native Termux app-UID execution of the same trusted `llama-cli`, fresh Android thermal/memory checks, and successful model verification. No app-isolation bypass, PRoot/chroot execution, ADB root command, or settings change was attempted. No default model was changed.
