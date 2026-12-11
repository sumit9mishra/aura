# AURA AI Core: local llama.cpp integration

Status: host-side adapter implemented and tested with a loopback mock server. A real phone inference and llama-server connection are still pending.

## Runtime wiring

Start llama.cpp with a local model and bind it to `127.0.0.1` only. The prepared Termux launcher also disables the web UI and agent features, uses CPU inference, one server slot and a 2,048-token context. It is a prototype launcher; it has not yet been run on the handset.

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
- Sends a non-streaming JSON request to the fixed `/v1/completions` path. It does not use HTTP proxy settings or follow redirects.
- Bounds UTF-8 prompt size, generation tokens, response bytes and socket timeout.
- Rejects non-200, malformed and oversized responses with a closed `InferenceUnavailable` error.
- Does not persist prompts or responses.

## Verification

`tests/test_llama_cpp_backend.py` uses a loopback mock HTTP server. Six tests pass, covering successful transport, fixed endpoint and body, loopback restrictions, request budgets, response size/format, server errors, and `SharedInferenceService` app authorization.

This verifies the Python adapter contract only. It does not establish Termux server availability, Android app-to-server networking, Debian PRoot interoperability, native Debian operation, model answer quality, or mobile latency.
