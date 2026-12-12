#!/usr/bin/env python3
"""Deterministic AURA engineering assistant CLI; no shell or device access."""
import argparse
import json
import sys

from .core import classify_log, compare_sha256


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    log_parser = sub.add_parser("classify-log")
    log_parser.add_argument("path")
    hash_parser = sub.add_parser("compare-sha256")
    hash_parser.add_argument("path")
    hash_parser.add_argument("expected")
    args = parser.parse_args()
    try:
        result = classify_log(args.path) if args.command == "classify-log" else compare_sha256(args.path, args.expected)
    except (OSError, ValueError) as exc:
        print(json.dumps({"schema": 1, "ok": False, "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=True, sort_keys=True))
    if args.command == "compare-sha256" and not result["match"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
