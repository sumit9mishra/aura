#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
bash "$ROOT/cloud/bootstrap/install_deps.sh"
exec bash "$ROOT/cloud/builds/run_candidate_acceptance.sh"
