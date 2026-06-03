#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 MODEL.xyz [charge] [uhf]"
  exit 1
fi

XYZ="$1"
CHARGE="${2:-0}"
UHF="${3:-0}"
BASE="$(basename "$XYZ" .xyz)"
WORK="xtb_${BASE}"

mkdir -p "$WORK"
cp "$XYZ" "$WORK/input.xyz"
cd "$WORK"

echo "[1/3] GFN2-xTB optimization"
xtb input.xyz --gfn 2 --opt tight --chrg "$CHARGE" --uhf "$UHF" | tee xtb_opt.log
cp xtbopt.xyz "${BASE}_gfn2_opt.xyz"

echo "[2/3] CREST conformer search"
crest "${BASE}_gfn2_opt.xyz" --gfn2 --chrg "$CHARGE" --uhf "$UHF" --T "${OMP_NUM_THREADS:-4}" | tee crest.log

echo "[3/3] Select conformer ensemble"
if [[ -f crest_conformers.xyz ]]; then
  cp crest_conformers.xyz "${BASE}_crest_conformers.xyz"
fi
if [[ -f crest_best.xyz ]]; then
  cp crest_best.xyz "${BASE}_crest_best.xyz"
fi

echo "Done: $WORK"
