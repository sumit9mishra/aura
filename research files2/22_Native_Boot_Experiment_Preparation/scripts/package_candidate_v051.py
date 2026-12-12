#!/usr/bin/env python3
"""Create and verify the portable, deterministic v0.5.1 source bundle."""
from __future__ import annotations

import hashlib
import json
import stat
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "candidate-v0.5"
ARTIFACTS = ROOT / "artifacts"
ARCHIVE = ARTIFACTS / "candidate-v0.5.1-source-20261212.zip"
TEMP_ARCHIVE = ARTIFACTS / "candidate-v0.5.1-source-20261212.zip.part"
EXTERNAL_SHA = ARTIFACTS / "candidate-v0.5.1-source-20261212.sha256"
MANIFEST_JSON = ROOT / "manifests" / "candidate-v0.5.1-source-manifest.json"


def normalized_bytes(path: Path) -> bytes:
    data = path.read_bytes()
    text = data.decode("utf-8")
    return text.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")


def main() -> int:
    if ARCHIVE.exists() or TEMP_ARCHIVE.exists() or EXTERNAL_SHA.exists() or MANIFEST_JSON.exists():
        raise SystemExit("refusing to overwrite an existing v0.5.1 delivery artifact")
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    MANIFEST_JSON.parent.mkdir(parents=True, exist_ok=True)
    files: list[Path] = []
    for base in ("README.md", "config", "src", "tests", "scripts"):
        path = SOURCE / base
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            files.extend(p for p in path.rglob("*") if p.is_file())
    files = sorted(p for p in files if "__pycache__" not in p.parts and p.suffix != ".pyc")
    if not files:
        raise SystemExit("candidate source selection was empty")

    payload: dict[str, bytes] = {}
    records: list[dict[str, object]] = []
    for path in files:
        relative = path.relative_to(SOURCE).as_posix()
        content = normalized_bytes(path)
        payload[relative] = content
        records.append({
            "path": relative,
            "size": len(content),
            "sha256": hashlib.sha256(content).hexdigest(),
            "mode": "0755" if path.suffix == ".sh" else "0644",
        })
    manifest_text = "".join(
        f"{hashlib.sha256(payload[item['path']]).hexdigest()}  {item['path']}\n"
        for item in records
    ).encode("utf-8")
    payload["SHA256SUMS"] = manifest_text
    records.append({
        "path": "SHA256SUMS",
        "size": len(manifest_text),
        "sha256": hashlib.sha256(manifest_text).hexdigest(),
        "mode": "0644",
    })

    with zipfile.ZipFile(TEMP_ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=9, strict_timestamps=True) as archive:
        for relative, content in sorted(payload.items()):
            name = f"candidate-v0.5.1/{relative}"
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 12, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            mode = 0o755 if relative.endswith(".sh") else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            archive.writestr(info, content, compress_type=zipfile.ZIP_DEFLATED,
                             compresslevel=9)

    with zipfile.ZipFile(TEMP_ARCHIVE, "r") as archive:
        corrupt = archive.testzip()
        if corrupt is not None:
            raise SystemExit(f"ZIP_CRC_FAIL entry={corrupt}")
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise SystemExit("ZIP_DUPLICATE_ENTRY")
        for name in names:
            if "\\" in name or name.startswith("/") or ".." in Path(name).parts:
                raise SystemExit(f"ZIP_PATH_INVALID {name}")
            if "\r" in archive.read(name).decode("utf-8"):
                raise SystemExit(f"ZIP_CR_LINE_ENDING {name}")
        for relative, expected in payload.items():
            name = f"candidate-v0.5.1/{relative}"
            if archive.read(name) != expected:
                raise SystemExit(f"ZIP_CONTENT_MISMATCH {relative}")

    TEMP_ARCHIVE.replace(ARCHIVE)
    archive_hash = hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()
    EXTERNAL_SHA.write_text(f"{archive_hash}  {ARCHIVE.name}\n", encoding="ascii",
                            newline="\n")
    report = {
        "schema": 1,
        "archive": ARCHIVE.name,
        "archive_sha256": archive_hash,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_directory": str(SOURCE),
        "entry_count": len(payload),
        "zip_entry_paths": "forward-slash",
        "text_line_endings": "LF",
        "files": records,
    }
    MANIFEST_JSON.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                             encoding="utf-8", newline="\n")
    print(f"PACKAGE_PASS archive={ARCHIVE}")
    print(f"PACKAGE_SHA256={archive_hash}")
    print(f"PACKAGE_ENTRIES={len(payload)}")
    print(f"EXTERNAL_SHA256={EXTERNAL_SHA}")
    print(f"MANIFEST={MANIFEST_JSON}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
