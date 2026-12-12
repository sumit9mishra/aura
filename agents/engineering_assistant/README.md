# AURA Engineering Assistant

The deterministic layer reads bounded local build logs, classifies compiler and test failures, checks artifact SHA-256 values, and emits JSON. It never executes log text, shell commands, phone operations, trading actions, or generated code.

The optional Google ADK bridge accepts only a short sanitized question and structured findings. Its ADK agent has no tools. It is advisory: test exit codes and hash comparisons remain the acceptance authority. The bridge is not run automatically and requires a separately configured ADK model/authentication environment.

The adapter follows Google's documented [`LlmAgent`](https://google.github.io/adk-docs/agents/llm-agents/) and [`InMemoryRunner`](https://github.com/google/adk-python/blob/main/docs/guides/runners/runner/index.md) APIs. This session verified the code's Python syntax, but did not install ADK, configure model auth, or make a Gemini request.

Run deterministic tests with `python -m unittest discover -s agents/engineering_assistant/tests -v`.

Run a log review with `python -m agents.engineering_assistant.cli classify-log path/to/build.log`.

## Boundaries

- Input files are limited to 20 MiB; reported lines are redacted and truncated.
- No subprocesses are started by the assistant.
- The ADK path has no tool definitions and receives no raw project directory, credentials, device identifiers, or firmware.
- AI text never changes an acceptance result.
