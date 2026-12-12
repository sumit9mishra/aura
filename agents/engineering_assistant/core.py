"""Bounded, deterministic log and artifact checks for AURA engineering."""
from __future__ import annotations

import hashlib
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

MAX_LOG_BYTES = 20 * 1024 * 1024
MAX_FINDINGS = 500
MAX_LINE_CHARS = 600

_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("credential", re.compile(r"(?i)(authorization\s*:\s*bearer\s+)[^\s,;]+")),
    ("credential", re.compile(r"(?i)((?:api[_-]?key|access[_-]?token|password|passwd|secret)\s*[=:]\s*)[^\s,;]+")),
    ("credential", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("phone_identifier", re.compile(r"(?i)\b(?:imei|serial(?:no)?|android_id)\s*[=:]\s*[A-Za-z0-9._:-]+")),
)


@dataclass(frozen=True)
class Finding:
    category: str
    severity: str
    line: int
    message: str


def redact(text: str) -> str:
    """Remove common secrets and personal identifiers before returning text."""
    result = text
    for label, pattern in _PATTERNS:
        if label == "private_key":
            result = pattern.sub("[REDACTED_PRIVATE_KEY]", result)
        elif label in {"email", "phone_identifier"}:
            result = pattern.sub("[REDACTED_" + label.upper() + "]", result)
        else:
            result = pattern.sub(r"\1[REDACTED]" if pattern.groups else "[REDACTED_CREDENTIAL]", result)
    return result


def classify_lines(lines: Iterable[str]) -> list[Finding]:
    """Classify common build/test markers without interpreting commands."""
    findings: list[Finding] = []
    compiler = re.compile(r"^(.*?):(\d+)(?::\d+)?:\s*(fatal error|error|warning):\s*(.*)$", re.I)
    patterns = (
        ("test_failure", "error", re.compile(r"\b(?:TEST_FAIL|FAIL(?:ED)?|not ok\b)\b", re.I)),
        ("test_pass", "info", re.compile(r"\b(?:TEST_PASS|PASS|passed)\b", re.I)),
        ("environment", "error", re.compile(r"\b(?:command not found|no such file or directory|permission denied|wsl/e_accessdenied)\b", re.I)),
        ("timeout", "error", re.compile(r"\b(?:timeout|timed out|deadline exceeded)\b", re.I)),
        ("hash_mismatch", "error", re.compile(r"\b(?:sha(?:-?256)? mismatch|checksum mismatch|hash mismatch)\b", re.I)),
    )
    for number, original in enumerate(lines, 1):
        safe = redact(original.rstrip("\r\n"))
        if len(safe) > MAX_LINE_CHARS:
            safe = safe[:MAX_LINE_CHARS] + " [truncated]"
        match = compiler.search(safe)
        if match:
            severity = "warning" if match.group(3).lower() == "warning" else "error"
            category = "compiler_warning" if severity == "warning" else "compiler_error"
            findings.append(Finding(category, severity, number, safe))
        else:
            for category, severity, pattern in patterns:
                if pattern.search(safe):
                    findings.append(Finding(category, severity, number, safe))
                    break
        if len(findings) >= MAX_FINDINGS:
            findings.append(Finding("limit", "warning", number, "Finding limit reached; input review is partial."))
            break
    return findings


def classify_log(path: str | Path) -> dict:
    source = Path(path)
    size = source.stat().st_size
    if size > MAX_LOG_BYTES:
        raise ValueError(f"log exceeds {MAX_LOG_BYTES} byte limit")
    text = source.read_text(encoding="utf-8", errors="replace")
    findings = classify_lines(text.splitlines())
    return {
        "schema": 1,
        "source_name": source.name,
        "source_bytes": size,
        "finding_count": len(findings),
        "error_count": sum(item.severity == "error" for item in findings),
        "warning_count": sum(item.severity == "warning" for item in findings),
        "findings": [asdict(item) for item in findings],
    }


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def compare_sha256(path: str | Path, expected: str) -> dict:
    if not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError("expected SHA-256 must be 64 hexadecimal characters")
    observed = sha256_file(path)
    expected_lower = expected.lower()
    return {
        "schema": 1,
        "source_name": Path(path).name,
        "expected_sha256": expected_lower,
        "observed_sha256": observed,
        "match": observed == expected_lower,
    }
