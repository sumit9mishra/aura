#!/usr/bin/env python3
"""Read-only audit of exact CPH2411 boot v4 and vendor_boot v4 ramdisks.

No source image is modified and no component is extracted to disk. The report
records offsets, hashes, /init entries, and the AOSP merge-order implication.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.util
import json
import stat
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
VENDOR_PARSER = ROOT / "research files" / "phase28a1-delivery" / "v04-prototype" / "aura_vendor_boot_inspect.py"
PAGE = 4096


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def align(value: int, boundary: int) -> int:
    return (value + boundary - 1) // boundary * boundary


def load_vendor_parser():
    spec = importlib.util.spec_from_file_location("aura_existing_vendor_boot_parser", VENDOR_PARSER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"existing parser unavailable: {VENDOR_PARSER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def decode_ramdisk(data: bytes, parser) -> tuple[str, bytes]:
    if data.startswith(b"\x1f\x8b"):
        return "gzip", gzip.decompress(data)
    if data.startswith((b"\x04\x22\x4d\x18", b"\x02\x21\x4c\x18")):
        return "lz4", parser.decompress_ramdisk(data)
    if data.startswith((b"070701", b"070702")):
        return "uncompressed-newc", data
    raise ValueError(f"unsupported ramdisk compression magic: {data[:8].hex()}")


def init_records(entries: list[dict[str, object]]) -> list[dict[str, object]]:
    result = []
    for entry in entries:
        name = str(entry["name"]).lstrip("./")
        if name == "init" or name.endswith("/init"):
            raw_mode = int(entry["mode"])
            content = bytes(entry["data"])
            result.append({
                "path": str(entry["name"]),
                "mode": oct(raw_mode),
                "type": "symlink" if stat.S_ISLNK(raw_mode) else "regular" if stat.S_ISREG(raw_mode) else "other",
                "size": int(entry["size"]),
                "target": content.decode("utf-8", errors="replace") if stat.S_ISLNK(raw_mode) else None,
                "sha256": sha(content) if content and stat.S_ISREG(raw_mode) else None,
                "elf_machine": struct.unpack_from("<H", content, 18)[0] if len(content) >= 20 and content[:4] == b"\x7fELF" else None,
            })
    return result


def inspect_boot(path: Path, parser) -> dict[str, object]:
    image = path.read_bytes()
    if image[:8] != b"ANDROID!" or len(image) < PAGE:
        raise ValueError(f"not an Android boot image: {path}")
    header_version = struct.unpack_from("<I", image, 40)[0]
    if header_version != 4:
        raise ValueError(f"expected boot header v4, got {header_version}")
    kernel_size = struct.unpack_from("<I", image, 8)[0]
    ramdisk_size = struct.unpack_from("<I", image, 12)[0]
    header_size = struct.unpack_from("<I", image, 20)[0]
    signature_size = struct.unpack_from("<I", image, 1580)[0]
    kernel_start = PAGE
    kernel_end = kernel_start + kernel_size
    ramdisk_start = align(kernel_end, PAGE)
    ramdisk_end = ramdisk_start + ramdisk_size
    signature_start = align(ramdisk_end, PAGE)
    signature_end = signature_start + signature_size
    if header_size != 1584 or signature_end > len(image):
        raise ValueError("boot v4 header size or component bounds are invalid")
    kernel = image[kernel_start:kernel_end]
    ramdisk = image[ramdisk_start:ramdisk_end]
    compression, cpio = decode_ramdisk(ramdisk, parser)
    entries = parser.parse_cpio_newc(cpio)
    return {
        "path": str(path), "image_bytes": len(image), "image_sha256": sha(image),
        "header_version": header_version, "header_size": header_size, "page_size": PAGE,
        "kernel_offset": kernel_start, "kernel_bytes": kernel_size, "kernel_sha256": sha(kernel),
        "ramdisk_offset": ramdisk_start, "ramdisk_bytes": ramdisk_size,
        "ramdisk_sha256": sha(ramdisk), "ramdisk_compression": compression,
        "decoded_cpio_bytes": len(cpio), "cpio_entries": len(entries),
        "signature_offset": signature_start, "signature_size": signature_size,
        "init_entries": init_records(entries),
    }


def inspect_vendor(path: Path, parser) -> dict[str, object]:
    image = path.read_bytes()
    if image[:8] != b"VNDRBOOT" or len(image) < 2132:
        raise ValueError(f"not an Android vendor_boot image: {path}")
    version, page = struct.unpack_from("<II", image, 8)
    if version != 4 or page != PAGE:
        raise ValueError(f"expected vendor_boot v4/page 4096, got version={version} page={page}")
    ramdisk_size = struct.unpack_from("<I", image, 24)[0]
    dtb_size = struct.unpack_from("<I", image, 2100)[0]
    table_size, count, entry_size, table_version = struct.unpack_from("<IIII", image, 2112)
    if table_size != count * entry_size or entry_size < 108:
        raise ValueError("vendor ramdisk table is inconsistent")
    ramdisk_start = page
    dtb_start = align(ramdisk_start + ramdisk_size, page)
    table_start = align(dtb_start + dtb_size, page)
    if table_start + table_size > len(image):
        raise ValueError("vendor_boot ramdisk table exceeds image")
    fragments = []
    for index in range(count):
        offset = table_start + index * entry_size
        size, fragment_offset, fragment_type = struct.unpack_from("<III", image, offset)
        name = image[offset + 12:offset + 44].split(b"\0", 1)[0].decode("ascii", errors="replace")
        if fragment_offset + size > ramdisk_size:
            raise ValueError(f"vendor ramdisk fragment {index} exceeds ramdisk area")
        compressed = image[ramdisk_start + fragment_offset:ramdisk_start + fragment_offset + size]
        compression, cpio = decode_ramdisk(compressed, parser)
        entries = parser.parse_cpio_newc(cpio)
        fragments.append({
            "index": index, "name": name, "type": fragment_type,
            "compressed_bytes": size, "compressed_sha256": sha(compressed),
            "compression": compression, "decoded_cpio_bytes": len(cpio),
            "cpio_entries": len(entries), "init_entries": init_records(entries),
            "first_stage_init_paths": [str(e["name"]) for e in entries if str(e["name"]).lstrip("./").startswith("first_stage_ramdisk/") and str(e["name"]).endswith("/init")],
        })
    return {
        "path": str(path), "image_bytes": len(image), "image_sha256": sha(image),
        "header_version": version, "page_size": page, "vendor_ramdisk_bytes": ramdisk_size,
        "dtb_bytes": dtb_size, "table_count": count, "table_entry_size": entry_size,
        "table_version": table_version, "fragments": fragments,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boot", action="append", type=Path, required=True, help="boot.img to inspect (repeatable)")
    parser.add_argument("--vendor-boot", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cpio_parser = load_vendor_parser()
    report = {
        "scope": "read-only offline exact OOS14 .640 boot/vendor_boot CPIO audit; no images extracted or modified",
        "boot_images": [inspect_boot(path, cpio_parser) for path in args.boot],
        "vendor_boot": inspect_vendor(args.vendor_boot, cpio_parser),
        "aosp_merge_rule": "AOSP v4 boot protocol places the vendor ramdisk before the generic boot ramdisk; the generic /init is therefore expected to be later in the combined archive. Exact CPH2411 LK assembly/fixups remain unverified.",
        "aosp_sources": [
            "https://source.android.com/docs/core/architecture/partitions/generic-boot",
            "https://source.android.com/docs/core/architecture/partitions/vendor-boot-partitions",
            "https://source.android.com/docs/core/architecture/bootloader/boot-image-header",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"AUDIT=PASS boot_images={len(report['boot_images'])} vendor_fragments={report['vendor_boot']['table_count']} output={args.output}")
    for item in report["boot_images"]:
        print(f"BOOT={Path(item['path']).name} bytes={item['image_bytes']} sha256={item['image_sha256']} kernel_sha256={item['kernel_sha256']} ramdisk={item['ramdisk_compression']} signature_size={item['signature_size']} init={item['init_entries']}")
    for frag in report["vendor_boot"]["fragments"]:
        print(f"VENDOR_FRAGMENT={frag['index']} name={frag['name']!r} type={frag['type']} init={frag['init_entries']} first_stage_init={frag['first_stage_init_paths']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
