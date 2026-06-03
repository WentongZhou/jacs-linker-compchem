param(
  [string]$ProjectRoot = "C:\Users\WentongZhou\.openclaw\workspace",
  [string]$ModelCsv = "reports\jacs_linker_compchem\02_model_library\model_set.csv",
  [string]$OutDir = "scripts\jacs_linker_compchem\05_workflows\stage1_models"
)

$ErrorActionPreference = "Stop"

$absCsv = Join-Path $ProjectRoot $ModelCsv
$absOut = Join-Path $ProjectRoot $OutDir
New-Item -ItemType Directory -Force -Path $absOut | Out-Null

Write-Host "Stage 1: build XYZ files from SMILES"
python (Join-Path $ProjectRoot "scripts\jacs_linker_compchem\01_xtb_crest\smiles_to_xyz.py") --csv $absCsv --out $absOut

Write-Host ""
Write-Host "Next manual step in Linux/WSL/HPC:"
Write-Host "  cd $absOut"
Write-Host "  for f in *.xyz; do bash ../../01_xtb_crest/run_xtb_crest.sh `"`$f`" 0 0; done"
