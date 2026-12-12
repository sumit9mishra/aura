# Cloud-side agent boundary

Cloud build jobs use deterministic scripts and produce logs, JSON summaries, and checksums. They do not provision VMs, store credentials, call the phone, or use an LLM to decide acceptance. The optional local Gemini ADK reviewer is in `agents/engineering_assistant/adk_bridge.py`; it receives sanitized findings only and has no tools.
