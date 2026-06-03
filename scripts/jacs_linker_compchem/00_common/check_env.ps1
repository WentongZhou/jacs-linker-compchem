param(
  [string[]]$Commands = @("xtb", "crest", "define", "ridft", "jobex", "aoforce", "gmx", "python")
)

Write-Host "Checking computational chemistry environment..."
foreach ($cmd in $Commands) {
  $found = Get-Command $cmd -ErrorAction SilentlyContinue
  if ($found) {
    Write-Host ("OK   {0} -> {1}" -f $cmd, $found.Source)
  } else {
    Write-Host ("MISS {0}" -f $cmd)
  }
}

Write-Host ""
Write-Host "Notes:"
Write-Host "- TURBOMOLE commands usually require the TURBODIR environment."
Write-Host "- xTB/CREST are easiest to run in Linux/WSL/HPC shell."
Write-Host "- GROMACS command may be 'gmx' or versioned, e.g. 'gmx_mpi'."
