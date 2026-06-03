# Script Package

This folder contains runnable templates for the linker project.

Recommended order:

1. Check environment:
   `powershell -File 00_common/check_env.ps1`

2. Generate starter XYZ files from the model CSV:
   `powershell -File 05_workflows/run_stage1_screening.ps1`

3. Run xTB/CREST in Linux, WSL, or HPC:
   `bash 01_xtb_crest/run_xtb_crest.sh HYD_01.xyz 0 0`

4. Move selected conformers into TURBOMOLE folders and run:
   `bash 02_turbomole/run_tm_min_freq.sh HYD_01_crest_best.xyz`

5. Build MD topology:
   `bash 03_md_gromacs/make_topology_acpype.sh molecule.mol2 0`

6. Run GROMACS after assembling `system.gro` and `system.top`:
   `bash 03_md_gromacs/run_gromacs_box.sh system.gro system.top`

7. Analyze accessibility:
   `python 04_analysis/analyze_linker_accessibility.py --top md.gro --traj md.xtc --linker-selection "resname LNK" --reactive-selection "resname LNK and name S1 S2"`

8. Combine DFT and MD results:
   `python 04_analysis/make_release_map.py --input example_release_inputs.csv --output release_map.csv`

Assumptions:

- The xTB/CREST/TURBOMOLE scripts are written for Linux-like shells.
- The PowerShell scripts are only wrappers for Windows/OpenClaw workspace use.
- The provided model SMILES are minimal examples and must be chemically
  validated before production calculations.
