# Reaction Templates

These templates define the first-pass computational chemistry models. They
are intentionally capped and simplified. Before production calculations, each
SMILES should be redrawn, protonation states assigned, and atom numbering
checked against the intended reaction coordinate.

## Hydrazone hydrolysis

Trigger: acid and water.

Minimal pathway:

1. Protonation of imine nitrogen or hydrazone-adjacent nitrogen.
2. Water addition to imine carbon.
3. Carbinolamine intermediate formation.
4. C-N bond cleavage to carbonyl compound and hydrazide fragment.

Suggested scan coordinates:

- Water oxygen to imine carbon distance.
- C=N bond length.
- C-N hydrazide bond length in the decomposition step.

## Oxime hydrolysis

Trigger: acid and water.

The oxime pathway is analogous to hydrazone hydrolysis but expected to have
higher barriers and better neutral/acidic selectivity. Compare aldoxime,
ketoxime, oxime ether, and oxime carbonate caps.

Suggested scan coordinates:

- Water oxygen to oxime carbon distance.
- C=N bond length.
- N-O bond and C-O cap stability if oxime ether models are used.

## Orthoester hydrolysis

Trigger: acid and water.

Minimal pathway:

1. Protonation of an orthoester oxygen.
2. C-O bond cleavage or water-assisted substitution.
3. Oxocarbenium-like intermediate formation.
4. Conversion to ester/alcohol fragments.

Compare linear, five-membered cyclic, and six-membered cyclic orthoesters.

## Disulfide and pyridazinedione exchange

Trigger: GSH or thiolate.

Minimal pathway:

1. Nucleophilic attack of thiolate on one sulfur.
2. S-S bond elongation.
3. Leaving thiolate release or mixed disulfide formation.

Suggested reaction coordinate:

- S_nucleophile to S_linker distance.
- S-S linker bond length.

Run both neutral thiol and thiolate models. The thiolate pathway estimates
intrinsic reactivity; neutral thiol calculations are a sensitivity check.

## Arylsulfate-self-immolative linker

Trigger: sulfatase followed by self-immolation.

First-stage model:

1. Treat enzymatic desulfation as producing the phenolate or phenol form.
2. Compute PAB-type 1,6-elimination.
3. Release methylamine or methanol surrogate payload from carbamate/carbonate.

Suggested reaction coordinate:

- Benzylic C-O bond cleavage.
- C-N or C-O payload bond cleavage.
- Quinone methide formation coordinate.

Enzyme docking or QM/MM can be added later for ARSA/ARSB specificity.
