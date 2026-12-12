#!/usr/bin/env bash
set -Eeuo pipefail
export LC_ALL=C

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BUILD="$ROOT/build/debian-virt-kernel"
SUITE="${AURA_DEBIAN_SUITE:-trixie}"
BASE="https://deb.debian.org/debian"
KEYRING="/usr/share/keyrings/debian-archive-keyring.gpg"
mkdir -p "$BUILD"
command -v curl >/dev/null && command -v gpgv >/dev/null && command -v dpkg-deb >/dev/null
test -r "$KEYRING" || { echo "DEBIAN_KEYRING_MISSING install debian-archive-keyring" >&2; exit 2; }

curl --connect-timeout 15 --max-time 180 --fail --silent --show-error --location \
    "$BASE/dists/$SUITE/InRelease" \
    -o "$BUILD/InRelease"
gpgv --keyring "$KEYRING" "$BUILD/InRelease" 2>&1 | tee "$BUILD/inrelease-verification.log"
curl --connect-timeout 15 --max-time 180 --fail --silent --show-error --location \
    "$BASE/dists/$SUITE/main/binary-arm64/Packages.xz" -o "$BUILD/Packages.xz"

python3 - "$BUILD/InRelease" "$BUILD/Packages.xz" "$BUILD/package-record.json" <<'PY'
import hashlib, json, lzma, re, subprocess, sys
from pathlib import Path

release_path, packages_path, record_path = map(Path, sys.argv[1:])
release = release_path.read_text(encoding="utf-8", errors="strict")
match = re.search(r"(?ms)^SHA256:\s*\n(.*?)(?=^[A-Za-z0-9-]+:|^-----BEGIN PGP SIGNATURE-----)", release)
if not match:
    raise SystemExit("signed InRelease has no SHA256 index")
expected = None
for line in match.group(1).splitlines():
    fields = line.split()
    if len(fields) == 3 and fields[2] == "main/binary-arm64/Packages.xz":
        expected = fields[0]
        break
if expected is None or hashlib.sha256(packages_path.read_bytes()).hexdigest() != expected:
    raise SystemExit("Debian Packages.xz hash does not match signed InRelease")
text = lzma.decompress(packages_path.read_bytes()).decode("utf-8", errors="strict")
candidates = []
for paragraph in text.split("\n\n"):
    fields = {}
    for line in paragraph.splitlines():
        if line and not line[0].isspace() and ": " in line:
            key, value = line.split(": ", 1)
            fields[key] = value
    package = fields.get("Package", "")
    if (fields.get("Architecture") == "arm64" and
            re.fullmatch(r"linux-image-[0-9][^ ]*-arm64", package) and
            fields.get("Filename") and fields.get("SHA256")):
        candidates.append({"package": package, "version": fields["Version"],
                           "filename": fields["Filename"], "sha256": fields["SHA256"]})
if not candidates:
    raise SystemExit("no versioned Debian arm64 kernel image package in signed index")
candidate = candidates[0]
for item in candidates[1:]:
    newer = subprocess.run(
        ["dpkg", "--compare-versions", item["version"], "gt", candidate["version"]],
        check=False)
    if newer.returncode == 0:
        candidate = item
record_path.write_text(json.dumps(candidate, sort_keys=True, indent=2) + "\n",
                       encoding="utf-8")
print(candidate["filename"])
PY

PACKAGE_PATH="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["filename"])' "$BUILD/package-record.json")"
PACKAGE_HASH="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["sha256"])' "$BUILD/package-record.json")"
curl --connect-timeout 15 --max-time 180 --fail --silent --show-error --location \
    "$BASE/$PACKAGE_PATH" -o "$BUILD/kernel.deb"
printf '%s  %s\n' "$PACKAGE_HASH" "$BUILD/kernel.deb" | sha256sum --check --status
mkdir -p "$BUILD/root"
dpkg-deb -x "$BUILD/kernel.deb" "$BUILD/root"
KERNEL="$(find "$BUILD/root/boot" -maxdepth 1 \( -type f -o -type l \) \
    -name 'vmlinuz-*' -print -quit)"
CONFIG="$(find "$BUILD/root/boot" -maxdepth 1 -type f -name 'config-*' -print -quit)"
test -n "$KERNEL" && test -r "$CONFIG"
KERNEL="$(readlink -f "$KERNEL")"
for option in CONFIG_ARM64 CONFIG_BLK_DEV_INITRD CONFIG_PROC_FS \
              CONFIG_SERIAL_AMBA_PL011 CONFIG_SERIAL_AMBA_PL011_CONSOLE; do
    grep -Fx "$option=y" "$CONFIG" >/dev/null || {
        echo "QEMU_KERNEL_CONFIG_UNSUPPORTED option=$option package=$PACKAGE_PATH" >&2
        exit 2
    }
done
install -m 0644 "$KERNEL" "$BUILD/vmlinuz-arm64"
sha256sum "$BUILD/vmlinuz-arm64" "$BUILD/kernel.deb" "$BUILD/Packages.xz"
echo "DEBIAN_QEMU_KERNEL_READY package=$PACKAGE_PATH"
printf '%s\n' "$BUILD/vmlinuz-arm64"
