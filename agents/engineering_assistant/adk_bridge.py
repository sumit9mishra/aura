"""Optional no-tools Gemini ADK reviewer over sanitized findings only.

This module intentionally does not configure credentials, persist sessions,
run automatically, or define ADK tools. Acceptance remains deterministic.
"""
from __future__ import annotations

import json

MAX_INPUT_CHARS = 12_000
MAX_OUTPUT_CHARS = 4_000


async def review_findings(question: str, findings: dict, model: str) -> str:
    if not question.strip() or len(question) > 1000:
        raise ValueError("question must contain 1..1000 characters")
    if not model.strip() or len(model) > 120:
        raise ValueError("supply a configured ADK model name")
    payload = json.dumps({"question": question, "findings": findings}, ensure_ascii=True)
    if len(payload) > MAX_INPUT_CHARS:
        raise ValueError("sanitized findings exceed the ADK input bound")
    try:
        from google.adk.agents import LlmAgent
        from google.adk.apps import App
        from google.adk.runners import InMemoryRunner
        from google.genai import types
    except ImportError as exc:
        raise RuntimeError("optional google-adk dependency is not installed") from exc

    app = App(
        name="aura_engineering_review",
        root_agent=LlmAgent(
            name="aura_engineering_review",
            model=model,
            instruction=(
                "Review only the supplied sanitized engineering findings. "
                "Explain likely cause and suggest a narrow source-level check. "
                "Never propose bypassing security, flashing a phone, running "
                "commands, or changing acceptance criteria. You have no tools. "
                "State uncertainty. Your response is advisory and cannot mark tests passed."
            ),
            tools=[],
        ),
    )
    runner = InMemoryRunner(app=app)
    session = await runner.session_service.create_session(
        app_name=app.name, user_id="aura-local-review", session_id="aura-review-once"
    )
    pieces: list[str] = []
    try:
        async for event in runner.run_async(
            user_id="aura-local-review",
            session_id=session.id,
            new_message=types.Content(role="user", parts=[types.Part.from_text(text=payload)]),
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        pieces.append(part.text)
        result = "\n".join(pieces).strip()
        return result[:MAX_OUTPUT_CHARS]
    finally:
        await runner.close()
