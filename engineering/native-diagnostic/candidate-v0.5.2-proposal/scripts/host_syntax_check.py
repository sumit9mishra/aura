#!/usr/bin/env python
"""Parse the C translation units with pycparser when no native compiler exists.

This is a syntax-only fallback. It does not perform C type checking, linking,
ABI validation, or replace the GCC/ARM64-QEMU acceptance script.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from pycparser import CParser
from pycparser.c_parser import ParseError

ROOT = Path(__file__).resolve().parents[1]
HEADER = (ROOT / "src" / "aura_core.h").read_text(encoding="utf-8")
PREAMBLE = r"""
typedef unsigned long size_t;
typedef long ssize_t;
typedef long time_t;
typedef unsigned int mode_t;
typedef unsigned long dev_t;
typedef int pid_t;
typedef int sig_atomic_t;
typedef int FILE;
typedef int DIR;
typedef int va_list;
struct timespec { long tv_sec; long tv_nsec; };
struct rlimit { unsigned long rlim_cur; unsigned long rlim_max; };
struct pollfd { int fd; short events; short revents; };
struct sigaction { void (*sa_handler)(int); int sa_mask; };
struct dirent { char d_name[256]; };
static void check_result(const char *name, int condition);
"""
MACROS = {
    "AURA_MAX_SENSORS": "64",
    "AURA_TYPE_MAX": "96",
    "AURA_BOARD_MAX": "32",
    "AURA_FIRMWARE_MAX": "64",
    "PATH_MAX": "4096",
    "AURA_CMD_MAX": "128",
}


def select_conditional_branches(text: str, definitions: set[str]) -> str:
    output: list[str] = []
    stack: list[tuple[bool, bool, bool]] = []
    active = True
    for line in text.splitlines():
        directive = line.strip()
        match = re.fullmatch(r"#\s*(ifdef|ifndef)\s+([A-Za-z_][A-Za-z0-9_]*)", directive)
        if match:
            parent = active
            condition = (match.group(2) in definitions)
            if match.group(1) == "ifndef":
                condition = not condition
            stack.append((parent, condition, False))
            active = parent and condition
            output.append("")
            continue
        if directive == "#else" and stack:
            parent, condition, seen_else = stack[-1]
            if seen_else:
                raise ValueError("duplicate #else in source")
            stack[-1] = (parent, condition, True)
            active = parent and not condition
            output.append("")
            continue
        if directive == "#endif" and stack:
            parent, _, _ = stack.pop()
            active = parent
            output.append("")
            continue
        if active:
            output.append(line)
        else:
            output.append("")
    if stack:
        raise ValueError("unclosed conditional directive in source")
    return "\n".join(output)


def source_text(text: str) -> str:
    text = re.sub(r"^\s*#.*$", "", text, flags=re.MULTILINE)
    for macro, value in MACROS.items():
        text = re.sub(rf"\b{macro}\b", value, text)
    return text


def main() -> int:
    parser = CParser()
    errors = 0
    total = 0
    sources = [ROOT / "src" / "aura_core.c",
               ROOT / "src" / "aura_init.c",
               ROOT / "tests" / "test_candidate.c"]
    for source in sources:
        text = source.read_text(encoding="utf-8")
        if source.name == "test_candidate.c":
            kept = []
            skipping_macro = False
            for line in text.splitlines():
                if line.lstrip().startswith("#define CHECK"):
                    skipping_macro = True
                    continue
                if skipping_macro:
                    if "} while (0)" in line:
                        skipping_macro = False
                    continue
                kept.append(line)
            text = "\n".join(kept)
            text = re.sub(r"\bCHECK\s*\(", "check_result(", text)
        variants = [("", set())]
        if source.name == "aura_init.c":
            variants = [("production", set()),
                        ("qemu-system", {"AURA_QEMU_SYSTEM_TEST"})]
        for variant, definitions in variants:
            total += 1
            variant_text = select_conditional_branches(text, definitions)
            unit = (PREAMBLE + source_text(HEADER) + source_text(variant_text))
            try:
                parser.parse(unit, filename=str(source.relative_to(ROOT)))
                suffix = f"_{variant}" if variant else ""
                print(f"SYNTAX_PASS {source.relative_to(ROOT)}{suffix}")
            except ParseError as exc:
                errors += 1
                print(f"SYNTAX_FAIL {source.relative_to(ROOT)}[{variant}]: {exc}")
    print(f"SYNTAX_SUMMARY passed={total - errors} failed={errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
