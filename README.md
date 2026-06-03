# JACS Linker Computational Chemistry

Computational research package for cleavable linkers in polymer-drug conjugates,
inspired by the JACS Perspective:

Karimi, F.; Locock, K. E. S.; Chiefari, J.; Williams, C. C.; Blackman, L. D.
*Challenges and Opportunities for Cleavable Linkers Used in Polymer-Drug
Conjugates.* Journal of the American Chemical Society, 2026.
https://doi.org/10.1021/jacs.6c03661

## Contents

- `reports/jacs_linker_compchem/01_research_plan/research_scheme.md`:
  multiscale research proposal.
- `reports/jacs_linker_compchem/02_model_library/model_set.csv`:
  capped model compounds grouped by linker class.
- `reports/jacs_linker_compchem/04_rdkit_validation/rdkit_validation_report.md`:
  RDKit validation report with 2D structure figures.
- `scripts/jacs_linker_compchem/01_xtb_crest`:
  xTB/CREST screening templates.
- `scripts/jacs_linker_compchem/02_turbomole`:
  TURBOMOLE DFT and scan templates.
- `scripts/jacs_linker_compchem/03_md_gromacs`:
  GROMACS MD templates.
- `scripts/jacs_linker_compchem/04_analysis`:
  accessibility, release-map, and RDKit validation scripts.

## Current Validation Status

The starter model set has been checked with RDKit 2025.09.5 in WSL:

- Valid RDKit SMILES: 16/16
- Invalid structures: 0
- Warnings: 2 placeholder/intent checks remain for `OXI_03` and `PD_01`

Open the report here:

`reports/jacs_linker_compchem/04_rdkit_validation/rdkit_validation_report.md`

The overview figure is:

`reports/jacs_linker_compchem/04_rdkit_validation/figures/model_overview.png`

## Notes

The structures are first-pass capped fragments for method development. Before
production xTB, TURBOMOLE, or MD runs, manually redraw target-specific linkers,
attachment points, protonation states, and reaction templates.
