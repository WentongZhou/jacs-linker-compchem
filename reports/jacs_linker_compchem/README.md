# JACS Linker Computational Chemistry Project

This project drafts a computable research plan inspired by:

Karimi, F.; Locock, K. E. S.; Chiefari, J.; Williams, C. C.; Blackman, L. D.
Challenges and Opportunities for Cleavable Linkers Used in Polymer-Drug
Conjugates. Journal of the American Chemical Society, 2026.
https://doi.org/10.1021/jacs.6c03661

Scope:

- Linker classes: hydrazone, oxime, orthoester, disulfide/pyridazinedione,
  arylsulfate-self-immolative.
- Methods: xTB/CREST for conformers and screening, TURBOMOLE for DFT/TS/COSMO,
  and MD for polymer microenvironment accessibility.
- Main scientific output: a release-design map coupling intrinsic reaction
  barriers with linker accessibility in polymer-drug conjugates.

Directory map:

- `01_research_plan/research_scheme.md`: full research scheme.
- `02_model_library/model_set.csv`: starter model compounds.
- `02_model_library/reaction_templates.md`: reaction pathways and model logic.
- `03_method_notes/software_and_literature_notes.md`: method notes and references.
- `04_rdkit_validation/rdkit_validation_report.md`: WSL RDKit validation report
  with 2D structure figures.

Executable templates are under:

- `scripts/jacs_linker_compchem/01_xtb_crest`
- `scripts/jacs_linker_compchem/02_turbomole`
- `scripts/jacs_linker_compchem/03_md_gromacs`
- `scripts/jacs_linker_compchem/04_analysis`
- `scripts/jacs_linker_compchem/05_workflows`

The scripts are templates. They assume Linux/WSL or an HPC shell for xTB,
CREST, TURBOMOLE, and GROMACS. Windows PowerShell helpers are included only
for environment checks and batch orchestration.
