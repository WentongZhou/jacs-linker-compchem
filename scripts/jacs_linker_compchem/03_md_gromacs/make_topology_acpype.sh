#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 molecule.mol2 [net_charge]"
  exit 1
fi

MOL2="$1"
CHARGE="${2:-0}"
BASE="$(basename "$MOL2" .mol2)"
WORK="top_${BASE}"

mkdir -p "$WORK"
cp "$MOL2" "$WORK/"
cd "$WORK"

echo "Generating GAFF/AM1-BCC topology through ACPYPE"
acpype -i "$(basename "$MOL2")" -c bcc -n "$CHARGE" -a gaff2 | tee acpype.log

echo "Inspect generated .itp, .gro, and charges before production MD."
