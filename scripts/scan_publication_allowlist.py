#!/usr/bin/env python3
"""Scan only the explicit repository publication allowlist; never print values."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import generate_repository_manifest as manifest

RULES = [
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("github_token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("oauth_token", re.compile(r"\bya29\.[0-9A-Za-z._-]{20,}\b")),
    ("bearer_credential", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{20,}")),
    ("password_assignment", re.compile(r"(?i)\b(?:password|passwd|client_secret|access_token)\s*[:=]\s*[^\s,;]{4,}")),
    ("private_email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("labeled_device_id", re.compile(r"(?i)\b(?:imei|serial(?:no)?|android_id)\s*[=:]\s*['\"]?[A-Za-z0-9._:-]{8,}")),
]


def main() -> int:
    files = manifest.curated_paths()
    findings: list[tuple[str, int, str]] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            findings.append((path.relative_to(manifest.ROOT).as_posix(), 0, "non_text_or_unreadable"))
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for label, pattern in RULES:
                if pattern.search(line):
                    findings.append((path.relative_to(manifest.ROOT).as_posix(), number, label))
    print(f"PUBLICATION_SCAN_FILES={len(files)}")
    print(f"PUBLICATION_SCAN_FINDINGS={len(findings)}")
    for path, line, label in findings:
        print(f"REVIEW {path}:{line} rule={label}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
