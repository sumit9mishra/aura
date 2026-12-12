#!/usr/bin/env python3
"""Write a small machine-readable acceptance summary without changing status."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import time


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", required=True, type=Path)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--exit-code", required=True, type=int)
    args = parser.parse_args()
    log = args.log.read_text(encoding="utf-8", errors="replace")
    artifacts = []
    build_dir = args.candidate / "build"
    if build_dir.exists():
        for path in sorted(p for p in build_dir.rglob("*") if p.is_file()):
            artifacts.append({"path": path.relative_to(args.candidate).as_posix(), "bytes": path.stat().st_size, "sha256": sha256(path)})
    summary = {
        "schema": 1,
        "finished_utc_epoch": int(time.time()),
        "process_exit_code": args.exit_code,
        "acceptance_pass": args.exit_code == 0 and "AURA_CLOUDSHELL_ACCEPTANCE_PASS" in log,
        "log_path": os.path.basename(args.log),
        "log_sha256": sha256(args.log),
        "test_pass_markers": len(re.findall(r"(?m)^TEST_PASS\b|_PASS(?:\s|$)", log)),
        "test_fail_markers": len(re.findall(r"(?m)^TEST_FAIL\b|_FAIL(?:\s|$)", log)),
        "artifacts": artifacts,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"SUMMARY_JSON={args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
