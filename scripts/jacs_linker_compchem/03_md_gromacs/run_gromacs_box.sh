#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 system.gro system.top"
  exit 1
fi

GRO="$1"
TOP="$2"
GMX="${GMX:-gmx}"

mkdir -p md_run
cp "$GRO" md_run/system.gro
cp "$TOP" md_run/system.top
cp "$(dirname "$0")"/mdp/*.mdp md_run/
cd md_run

echo "[1/4] Energy minimization"
$GMX grompp -f minim.mdp -c system.gro -p system.top -o em.tpr
$GMX mdrun -deffnm em

echo "[2/4] NVT equilibration"
$GMX grompp -f nvt.mdp -c em.gro -p system.top -o nvt.tpr
$GMX mdrun -deffnm nvt

echo "[3/4] NPT equilibration"
$GMX grompp -f npt.mdp -c nvt.gro -p system.top -o npt.tpr
$GMX mdrun -deffnm npt

echo "[4/4] Production MD"
$GMX grompp -f md.mdp -c npt.gro -p system.top -o md.tpr
$GMX mdrun -deffnm md

echo "Done: md_run/md.xtc"
