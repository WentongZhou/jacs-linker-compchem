# RDKit Model Validation Report

Input: `reports/jacs_linker_compchem/02_model_library/model_set.csv`

## Summary

- RDKit-valid models: 16/16
- Invalid models: 0
- Models with warnings: 2
- Linker classes: arylsulfate_self_immolative, disulfide, hydrazone, orthoester, oxime, pyridazinedione, self_immolative_spacer

## Overview Figure

![Model overview](figures/model_overview.svg)

## Class Figures

### arylsulfate_self_immolative

![arylsulfate_self_immolative](figures/arylsulfate_self_immolative.svg)

### disulfide

![disulfide](figures/disulfide.svg)

### hydrazone

![hydrazone](figures/hydrazone.svg)

### orthoester

![orthoester](figures/orthoester.svg)

### oxime

![oxime](figures/oxime.svg)

### pyridazinedione

![pyridazinedione](figures/pyridazinedione.svg)

### self_immolative_spacer

![self_immolative_spacer](figures/self_immolative_spacer.svg)

## Validation Table

| model_id | class | valid | formula | MW | charge | canonical SMILES | warnings |
|---|---|---:|---|---:|---:|---|---|
| HYD_01 | hydrazone | yes | C5H10N2O2 | 130.147 | 0 | `COC(=O)NN=C(C)C` |  |
| HYD_02 | hydrazone | yes | C10H14N2O | 178.235 | 0 | `COc1ccc(NN=C(C)C)cc1` |  |
| HYD_03 | hydrazone | yes | C11H14N2O2 | 206.245 | 0 | `CC(C)=NNC(=O)COc1ccccc1` |  |
| OXI_01 | oxime | yes | C5H9NO3 | 131.131 | 0 | `COC(=O)ON=C(C)C` |  |
| OXI_02 | oxime | yes | C10H13NO2 | 179.219 | 0 | `COc1ccc(ON=C(C)C)cc1` |  |
| OXI_03 | oxime | yes | C10H13NO2 | 179.219 | 0 | `CC(C)=NOCOc1ccccc1` | connectivity should be manually checked against intended oxime ether payload mimic |
| ORT_01 | orthoester | yes | C5H12O3 | 120.148 | 0 | `COC(C)(OC)OC` |  |
| ORT_02 | orthoester | yes | C5H10O3 | 118.132 | 0 | `COC1(C)OCCO1` |  |
| ORT_03 | orthoester | yes | C6H12O3 | 132.159 | 0 | `COC1(C)OCCCO1` |  |
| DIS_01 | disulfide | yes | C4H8O2S2 | 152.240 | 0 | `COC(=O)CSSC` |  |
| DIS_02 | disulfide | yes | C9H13NS2 | 199.344 | 0 | `CC(C)(C)SSc1ccccn1` |  |
| PD_01 | pyridazinedione | yes | C8H11N3O3 | 197.194 | 0 | `CN(C)C(=O)c1cc(=O)[nH]n(C)c1=O` | placeholder chemistry: redraw exact pyridazinedione model before production |
| ARS_01 | arylsulfate_self_immolative | yes | C9H11NO6S | 261.255 | 0 | `CNC(=O)OCc1ccc(OS(=O)(=O)O)cc1` |  |
| ARS_02 | arylsulfate_self_immolative | yes | C9H10N2O8S | 306.252 | 0 | `CNC(=O)OCc1ccc([N+](=O)[O-])cc1OS(=O)(=O)O` |  |
| PAB_01 | self_immolative_spacer | yes | C8H9NO3 | 167.164 | 0 | `NC(=O)OCc1ccc(O)cc1` |  |
| PAB_02 | self_immolative_spacer | yes | C8H10N2O2 | 166.180 | 0 | `NC(=O)Nc1ccc(CO)cc1` |  |

## Interpretation

- All `valid=yes` molecules passed RDKit parsing and sanitization, so they are usable as first-pass xTB/DFT/MD fragment models.
- Warnings indicate chemistry that is intentionally approximate or needs manual redrawing before production calculations.
- This check does not prove reaction templates, protonation states, or polymer attachment chemistry are chemically optimal; it only validates the current SMILES model layer.
