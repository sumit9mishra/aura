# AURA AI Assistant Architecture

## Local model options for CPH2411

The phone is a 12 GB SKU; prior OOS14 `/proc/meminfo` showed about 11.15 GiB visible to the kernel. OS, compositor, GPU buffers, caches and other apps reduce model headroom. CPU-only inference is feasible in principle; native Linux latency and thermals are unmeasured.

| Candidate | Parameters | Planning estimate | Notes |
|---|---:|---:|---|
| SmolLM2 1.7B Instruct | 1.7B | roughly 1–1.5 GiB for Q4 weights, plus runtime/KV cache | Conservative offline candidate; model page labels Apache-2.0 |
| Qwen3-4B | 4B | roughly 2.5–3 GiB for Q4 weights, plus runtime/KV cache | More capable candidate; model page labels Apache-2.0 |
| 7B/8B | 7–8B | roughly 4.5–5.5 GiB Q4 weights, plus runtime/cache | Might fit with a short context but leaves less room and may have higher latency/heat |

Estimates are not tested RSS or performance. Start with 4k–8k context and one active generation; store model only after checking free storage, license and provenance. [SmolLM2](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B) · [Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) · [llama.cpp quantization examples](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md).

`llama.cpp` is a plausible AArch64 Linux CPU runtime. Its 8B Q4_K_M example is about 4.9 GB, showing that weights alone consume significant memory. Mali G610 and an Android NPU temperature reading do not establish a supported Linux LLM accelerator; plan CPU-only first.

## Offline text and voice

Local inference and user-selected local-document retrieval can work offline after model/docs are installed. Network features (news/provider fetches, cloud fallback, updates) must be visibly marked. Speech is optional: `sherpa-onnx` supports offline ASR/TTS; `whisper.cpp` is an ASR candidate. Piper voice models each need a license check. Native microphone/speaker support is not established. [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) · [Piper voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md).

## Two separate app interfaces

- **HackLab API:** read selected finding/log/code, summarize reviewed skills, draft remediation, prepare scan proposal. Active scan still needs scope broker and approval.
- **Trade API:** read timestamped quote/candle, portfolio summary, deterministic risk or Time Machine result and explain it. AI cannot supply prices, change risk or submit orders.
- Each app can disable AI or choose offline/online mode independently. Trade data and HackLab captures are excluded from prompts unless the user selects a bounded local summary.

## Security boundary

Unprivileged local daemon, Unix socket only, typed allowlisted operations through the permission broker. No root/shell tool, raw device node, broker secrets or direct network-target authority. Bind approval to the specific resource/target, action and time. Treat outputs as untrusted; prompt injection cannot grant permissions.

## Build sequence and complexity

Prototype text-only local assistance and read-only typed APIs on a development machine; then measure memory, quality, power and temperature only after Linux boot/thermal safety exists. Add speech later. Complexity is medium/high; current blockers are native Linux boot, audio support and device performance measurement.
