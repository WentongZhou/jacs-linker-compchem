#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 structure.xyz"
  exit 1
fi

XYZ="$1"
BASE="$(basename "$XYZ" .xyz)"
WORK="tm_${BASE}_min"

mkdir -p "$WORK"
cp "$XYZ" "$WORK/${BASE}.xyz"
cd "$WORK"

if ! command -v x2t >/dev/null 2>&1; then
  echo "x2t not found. Load TURBOMOLE environment first."
  exit 2
fi

x2t "${BASE}.xyz" > coord

cat <<'MSG'
Next step is interactive:
  define

Suggested define choices:
  - read coord
  - use def2-SVP for screening
  - enable DFT and RI
  - set charge/multiplicity
  - optionally enable COSMO water

After define finishes, this script will continue if control exists.
MSG

if [[ ! -f control ]]; then
  define
fi

echo "[1/2] Geometry optimization"
jobex -ri -c 200 | tee jobex.log

echo "[2/2] Frequency calculation"
aoforce > aoforce.log

echo "Done: $WORK"
