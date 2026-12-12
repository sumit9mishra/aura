#!/usr/bin/env bash
set -Eeuo pipefail
if ! command -v dtc >/dev/null 2>&1; then echo 'dtc is required' >&2; exit 2; fi
if (($# == 0)); then echo 'usage: check_dts.sh file.dts [file.dts ...]' >&2; exit 2; fi
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
index=0
for source in "$@"; do
  [[ -f "$source" && "$source" == *.dts ]] || { echo "invalid DTS input: $source" >&2; exit 3; }
  dtc -I dts -O dtb -o "$tmp/$index.dtb" "$source"
  [[ -s "$tmp/$index.dtb" ]] || { echo "empty DTB result: $source" >&2; exit 4; }
  sha256sum "$source" "$tmp/$index.dtb"
  index=$((index + 1))
done
echo "AURA_DTS_COMPILE_PASS count=$index"
