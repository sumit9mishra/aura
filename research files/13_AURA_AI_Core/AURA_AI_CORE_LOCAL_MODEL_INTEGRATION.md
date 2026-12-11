# AURA AI Core: local llama.cpp integration

Status: verified in Debian PRoot on the OnePlus 10R. Qwen3-4B generated a correct answer through both CLI and the local llama.cpp server; Trade and HackLab service IDs passed through the shared adapter, and an unauthorized ID was rejected before inference.

## Runtime wiring

The validated Debian/glibc server ran inside the existing Debian PRoot, bound only to `127.0.0.1`, with CPU inference, one slot, 1,024-token context, web UI disabled and agent features disabled. The separate Termux/Bionic launcher remains untested. This setup runs on Android and is not native Debian boot.

In the AURA service process:

```python
from aura_core.inference import SharedInferenceService
from aura_core.llama_cpp_backend import LlamaCppServerBackend

backend = LlamaCppServerBackend(host="127.0.0.1", port=8080)
inference = SharedInferenceService(backend=backend)
answer = inference.generate("com.aura.trade", "Summarize this public market notice.", 128)
```

The `SharedInferenceService` remains the app authorization and prompt/output budget boundary. HackLab, Trade and other apps call it through their own app identifiers. The backend returns text only; it does not expose a shell, tool registry, broker, root interface, app database, or permission grant. Treat every model response as untrusted input.

## Adapter controls

- Accepts only literal loopback IP addresses; hostnames, LAN and internet addresses are rejected.
- Sends a non-streaming user-message request to the fixed `/v1/chat/completions` path so the server can apply the model's chat template. It does not use HTTP proxy settings or follow redirects.
- Bounds UTF-8 prompt size, generation tokens, response bytes and socket timeout.
- Rejects non-200, malformed and oversized responses with a closed `InferenceUnavailable` error.
- Does not persist prompts or responses.

## Verification

`tests/test_llama_cpp_backend.py` uses a loopback mock HTTP server. Six tests pass, covering successful transport, fixed endpoint and body, loopback restrictions, request budgets, response size/format, server errors, and `SharedInferenceService` app authorization.

The live run used Qwen3-4B Q4_K_M in Debian PRoot. Trade returned the required exact marker in 4.941 seconds and HackLab in 4.670 seconds; an unauthorized app ID was denied before model access. The server exited cleanly, and sampled HAL temperatures peaked at CPU 62.582 C, skin 31.037 C, battery 23.9 C with thermal status 0. Evidence is in `research files2/LLM_Readiness/logs/debian-server-core-integration-20261211T120421Z.log`, `debian-server-session-20261211T120421Z.log` and `debian-thermal-guard-v3-20261211T120428Z.jsonl`.

A PID-checked PRoot supervisor was then verified: it survives the launcher returning to the Termux prompt, serves a separate PRoot client, and stops the verified server child cleanly. Trade/HackLab responses were 4.833/4.684 seconds. The wake lock was released and an Android-shell connection check confirmed port 8080 closed after stop. See the `debian-persistent-*20261211T1217*.log` and thermal evidence in the readiness folder.

This validates the shared Python service and server transport in the Debian PRoot environment. It does not establish Android APK-to-server networking, production mobile UI integration, native Debian boot, sustained thermal performance, or suitability for financial/security tool execution. Model output remains untrusted text; the adapter grants no shell, root, tool or broker permissions.

Memory and Android-side networking were measured while the persistent server was running. The `llama-server` process reached about 4.84 GiB RSS/PSS and had zero process swap; the Android shell received HTTP 200 from its loopback health endpoint. After the PID-checked stop, the port refused connections. This remains a prototype security boundary: the server has no API key, and the Python app allowlist is enforced only when callers use `SharedInferenceService`; do not expose the server to LAN or privileged tools.
A one-thread Debian PRoot server also passed a separate-session Trade/HackLab test (7.920/7.401 seconds) with sampled CPU max 63.356 C; two-thread repeated inference was thermally aborted at CPU82.818 C after four completions. Treat one-thread mode as the current short-interaction candidate only, not a sustained-load result. Android's GPU service reports Mali-G610 MC6/Vulkan1.3, while Termux llama.cpp currently sees no Vulkan device; package install was blocked by disabled Wi-Fi/no route.