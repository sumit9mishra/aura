#!/usr/bin/env python3
"""Generate a metadata-only AURA workspace inventory and publish allowlist."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "AURA_REPOSITORY_MANIFEST.json"
ROOT_FILES = [
    ".gitattributes", ".gitignore", "README.md", "AGENTS.md", "AURA_CURRENT_STATE.md",
    "AURA_ENGINEERING_ROADMAP.md", "AURA_BUILD_INSTRUCTIONS.md",
    "AURA_GCP_HANDOFF.md", "AURA_PENDING_TASKS.md",
    "AURA_DECISION_REGISTER.md",
]
ALLOWED_FILES = ["scripts/generate_repository_manifest.py", "scripts/scan_publication_allowlist.py"]
ALLOWED_DIRS = ["agents", "cloud", "engineering"]
ALLOWED_RESEARCH_FILES = [
    "research files2/21_GCP_Build_Execution/00_Control/GCP_PREFLIGHT_AND_JOB_GATE.md",
    "research files2/21_GCP_Build_Execution/logs/gcp-preflight-redacted.txt",
    "research files2/21_GCP_Build_Execution/manifests/gcp-preflight-evidence.json",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/ROOTED_DEBIAN_CHROOT_VALIDATION_ACCEPTANCE.md",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/aura_acceptance.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/aura_mount_helper.py",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/aura_namespace_runner.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/aura_rooted_debian_device.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/check_compressors.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/find_offline_packages.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/inspect_apex_mounts.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/phase21_chroot_acceptance.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/phase21_rooted_debian_device.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/probe_termux_runtime.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/test_mount_namespace.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/test_mount_namespace_private.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/test_mount_ro.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/verify_archive_device.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/device/verify_archive_stream.sh",
    "research files2/20_Rooted_Debian_and_Hardware_Evidence/scripts/inspect_phase19_artifact.py",
    "research files2/22_Native_Boot_Experiment_Preparation/00_Control/AURA_V05_1_COMPILATION_REPAIR_AND_QEMU_HARNESS.md",
    "research files2/22_Native_Boot_Experiment_Preparation/00_Control/AURA_RESTORATION_AND_NATIVE_DIAGNOSTIC_CANDIDATE_v05.md",
    "research files2/22_Native_Boot_Experiment_Preparation/00_Control/AURA_ENGINEERING_CONSOLIDATION_AND_EXECUTION_20261212.md",
    "research files2/22_Native_Boot_Experiment_Preparation/scripts/audit_boot_ramdisk_precedence.py",
    "research files2/22_Native_Boot_Experiment_Preparation/scripts/aura_boot_restore.py",
    "research files2/22_Native_Boot_Experiment_Preparation/scripts/package_candidate_v051.py",
    "research files2/22_Native_Boot_Experiment_Preparation/tests/test_aura_boot_restore.py",
    "research files2/22_Native_Boot_Experiment_Preparation/tests/test_boot_ramdisk_audit.py",
    "research files2/LLM_Readiness/benchmarks/AURA_Qwen_comparison_20261212/START-HERE.txt",
    "research files2/LLM_Readiness/benchmarks/AURA_Qwen_comparison_20261212/compare.py",
    "research files2/LLM_Readiness/benchmarks/AURA_Qwen_comparison_20261212/test_compare.py",
    "research files2/LLM_Readiness/benchmarks/AURA_Qwen_comparison_20261212/TEST_RESULTS_20261212.md",
]
EXCLUDED_DIR_NAMES = {".git", "__pycache__", "build", "logs", ".aura-local-backups"}
CURATED_EXCLUDED_DIR_NAMES = EXCLUDED_DIR_NAMES | {".git"}
EXCLUDED_SUFFIXES = {".gguf", ".img", ".bin", ".zip", ".pem", ".key", ".jks", ".p12", ".pfx"}


def sha256(path: Path) -> str:
    canonical = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(canonical).hexdigest()


def inventory_workspace() -> dict:
    totals: dict[str, dict[str, int]] = {}
    total_files = 0
    total_bytes = 0
    for base, dirs, files in os.walk(ROOT, followlinks=False):
        current = Path(base)
        dirs[:] = [name for name in dirs if name not in EXCLUDED_DIR_NAMES and not (current / name).is_symlink()]
        for name in files:
            path = current / name
            if path.is_symlink():
                continue
            try:
                size = path.stat().st_size
            except OSError:
                continue
            relative = path.relative_to(ROOT)
            top = relative.parts[0] if relative.parts else "."
            item = totals.setdefault(top, {"files": 0, "bytes": 0})
            item["files"] += 1
            item["bytes"] += size
            total_files += 1
            total_bytes += size
    return {"file_count": total_files, "bytes": total_bytes, "top_level": totals}


def curated_paths() -> list[Path]:
    selected: set[Path] = set()
    for relative in ROOT_FILES + ALLOWED_FILES + ALLOWED_RESEARCH_FILES:
        path = ROOT / relative
        if path.is_file():
            selected.add(path)
    for relative in ALLOWED_DIRS:
        base = ROOT / relative
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if not path.is_file() or path.is_symlink():
                continue
            parts = path.relative_to(base).parts
            if any(part in CURATED_EXCLUDED_DIR_NAMES for part in parts):
                continue
            if path.suffix.lower() in EXCLUDED_SUFFIXES:
                continue
            if path.name.lower() in {"credentials.json", "application_default_credentials.json"}:
                continue
            selected.add(path)
    return sorted(selected)


def git_base() -> str | None:
    try:
        result = subprocess.run(
            ["git", "-c", "safe.directory=C:/AURA", "rev-parse", "HEAD"],
            cwd=ROOT, check=True, capture_output=True, text=True, timeout=5,
        )
        return result.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def main() -> int:
    files = []
    for path in curated_paths():
        files.append({
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
        })
    manifest = {
        "schema": 1,
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "base_commit": git_base(),
        "workspace_inventory": inventory_workspace(),
        "publication_scope": {
            "mode": "explicit source/document allowlist; no workspace-wide staging",
            "text_hash_normalization": "CRLF to LF, matching .gitattributes repository checkout policy",
            "curated_file_count": len(files),
            "manifest_self_excluded_from_its_own_hash_list": True,
            "curated_files": files,
            "excluded": [
                "proprietary firmware and OTA payloads",
                "stock/patched boot images and raw partition/device dumps",
                "model weights and generated inference outputs",
                "unredacted phone captures, serials and personal identifiers",
                "credentials, signing material, local backups and generated build/log files",
                "kernel/device-tree files without confirmed exact-revision provenance or redistribution review",
            ],
        },
        "source_provenance": {
            "laptop_v051_zip_sha256": "14ab27594ba9c0bfbf53d6a9a251aabd7050d1f322084f5541385d30a738ce5b",
            "independent_v051_expected_sha256": "7aa8376cefd44b7a0ce29403d56d8e804466277017bf67476bfe6eaceb130e82",
            "independent_archive_present": False,
        },
    }
    OUTPUT.write_bytes((json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    print(f"MANIFEST_WRITTEN={OUTPUT}")
    print(f"WORKSPACE_FILES={manifest['workspace_inventory']['file_count']}")
    print(f"CURATED_FILES={len(files)}")
    print(f"CURATED_SHA256_COUNT={len(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
