# Research Scheme

## Title

Multiscale computational design of cleavable linkers for polymer-drug
conjugates: xTB, TURBOMOLE DFT, and molecular dynamics workflow.

## Rationale

Cleavable polymer-drug conjugates promise controlled release, improved
pharmacokinetics, and reduced off-target toxicity, but clinical translation
is limited by incomplete control over linker stability, stimulus specificity,
drug release rate, and polymer heterogeneity. The motivating JACS Perspective
argues that pH-, redox-, enzyme-, ROS-, and externally triggered linkers often
fail because the stimulus is not sufficiently selective or because the linker
is embedded in a polymer environment that changes its accessibility and
release behavior.

The central computational problem is therefore not simply whether a bond can
break. The important question is whether the bond can break at the desired
rate in the desired biological microenvironment while remaining stable in
circulation. This requires combining intrinsic chemical reactivity with
polymer microenvironment descriptors.

## Central hypothesis

Drug release from cleavable polymer-drug conjugates is controlled by two
coupled factors:

1. The intrinsic activation free energy of the linker cleavage or
   self-immolation step.
2. The accessibility of the linker to water, protons, glutathione, or enzymes
   inside the polymer-drug conjugate architecture.

The working model is:

`k_release = k_intrinsic * A_microenvironment`

where `k_intrinsic` comes from TURBOMOLE DFT and `A_microenvironment` comes
from MD descriptors such as SASA, water residence, GSH contact probability,
buried fraction, local polarity, and drug clustering.

## Linker classes

Hydrazone linkers are used as the acid-labile baseline. They are chemically
well established but often suffer from nonspecific or premature cleavage.
The project will compute acid-catalyzed hydrolysis pathways under model
protonation states representing neutral plasma and acidic endosome/lysosome
conditions.

Oxime linkers are treated as hydrazone alternatives. The JACS Perspective
highlights their improved hydrolytic stability and better neutral/acidic
selectivity. The key question is whether this improved stability also creates
too much release resistance in polymer environments.

Orthoester linkers are treated as acid-triggered alternatives with tunable
ring-size effects. Linear, five-membered cyclic, and six-membered cyclic
orthoester models will be compared.

Disulfide and pyridazinedione linkers are treated as GSH-responsive systems.
The project compares simple disulfides, sterically tuned disulfides, and
pyridazinedione-like linkers for plasma stability versus intracellular GSH
responsiveness.

Arylsulfate-self-immolative linkers are treated as enzyme-triggered systems.
The first computational stage will model the post-sulfatase self-immolation
step, especially PAB-type 1,6-elimination. Enzyme docking or QM/MM can be
added later after the small-molecule and polymer accessibility models are
validated.

## Work packages

### WP1: Model library and conformer generation

Build capped minimal models for each linker class. Use `xtb` with GFN2-xTB
for geometry relaxation, and CREST for conformer-rotamer ensemble sampling.
The aim is to identify chemically reasonable low-energy conformers before
DFT optimization.

Outputs:

- Low-energy conformer ensembles.
- DFT-ready geometries.
- Protonation-state variants for acid-sensitive linkers.

### WP2: TURBOMOLE DFT reaction barriers

For each linker class, locate reactants, intermediates, transition states,
and products. Use a two-level protocol: fast DFT pre-optimization followed by
higher-level single-point or re-optimization with dispersion and COSMO water.

Recommended baseline:

- Pre-optimization: r2SCAN-3c or BP86-D4/def2-SVP.
- Production: PBE0-D4/def2-TZVP or a range-separated hybrid/def2-TZVP.
- Solvent: COSMO water; optionally low-dielectric model for buried polymer
  microenvironments.
- Frequencies: verify minima and transition states.

Outputs:

- Activation free energies.
- Reaction free energies.
- Key bond orders and charge changes.
- Rate constants estimated by Eyring theory.

### WP3: Polymer microenvironment MD

Create three polymer architectures:

- Linear water-soluble polymer-drug conjugates.
- Amphiphilic block copolymer micelle models.
- Brush/star-like polymer-drug conjugates.

For each architecture, test low, medium, and high drug loading. Simulate in
water and, for redox systems, include neutral GSH/GSH thiolate proxy species
or analyze GSH approach in separate small-box models.

Outputs:

- Linker SASA.
- Linker-water RDF and water residence time.
- GSH-linker contact probability.
- Linker buried fraction.
- Drug-drug aggregation metrics.
- Local polarity proxies.

### WP4: Coupled microkinetic model

Combine DFT barriers and MD accessibility descriptors to predict relative
release half-lives and selectivity indices. The initial model should be
simple and interpretable:

`k_eff = k_DFT * sigmoid(a*SASA + b*water_contact + c*GSH_contact - d*buried)`

The first version should rank designs rather than claim absolute release
times. Absolute calibration can be added if experimental release data are
available.

### WP5: Design map and paper figures

Generate a two-dimensional design map with intrinsic barrier on one axis and
microenvironment accessibility on the other. Color points by predicted release
half-life or selectivity index.

Expected figures:

1. Linker mechanism map.
2. TURBOMOLE DFT reaction profiles.
3. pH/GSH/enzyme-trigger selectivity comparison.
4. Polymer architecture and linker accessibility.
5. Drug loading versus buried fraction and release rate.
6. Final design map for linker selection.

## Success criteria

The project is successful if it produces a ranked, mechanistically explained
linker design map that identifies:

- Linkers likely to be stable in plasma.
- Linkers likely to release under acidic lysosomal conditions.
- Linkers likely to release under intracellular GSH.
- Linkers likely to fail because polymer architecture buries the cleavage site.
- Linker classes worth experimental validation.

## Key risks

Transition state searches may fail for flexible linkers. The mitigation is to
use constrained scans at xTB or low-level DFT, then feed approximate saddle
structures to TURBOMOLE `statpt`.

Small-molecule DFT may not transfer to polymer systems. The mitigation is to
explicitly include MD accessibility factors and use low-dielectric COSMO
single-points as a buried-environment sensitivity test.

Force-field parameters for unusual linkers may be incomplete. The mitigation
is to use OpenFF or GAFF/ACPYPE as a first pass, then manually inspect bonded
terms and charges before production MD.
