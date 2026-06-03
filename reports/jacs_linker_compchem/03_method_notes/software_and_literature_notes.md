# Software and Literature Notes

## Primary paper

Karimi, F.; Locock, K. E. S.; Chiefari, J.; Williams, C. C.; Blackman, L. D.
Challenges and Opportunities for Cleavable Linkers Used in Polymer-Drug
Conjugates. Journal of the American Chemical Society, 2026.
https://doi.org/10.1021/jacs.6c03661

Important points extracted from the paper:

- Polymer-drug conjugate release depends on linker chemistry and polymer
  architecture.
- pH-sensitive linkers can suffer from nonspecific release.
- Oxime and orthoester linkers are highlighted as opportunities for improved
  acid-responsive systems.
- Disulfide and thiol-pyridazinedione systems are highlighted for redox
  responsiveness.
- Phosphatase/sulfatase linkers and oxidoreductase-responsive linkers are
  opportunities borrowed from ADC/prodrug chemistry.
- Self-immolative spacers can expand payload compatibility and tune release.

## Linker literature

Bargh, J. D.; Isidro-Llobet, A.; Parker, J. S.; Spring, D. R. Cleavable
linkers in antibody-drug conjugates. Chemical Society Reviews, 2019, 48,
4361-4374. https://doi.org/10.1039/C8CS00676H

This review supports the broader linker classification and the need to tune
release mechanisms for controlled target-site cleavage.

Sulfatase-cleavable linkers for antibody-drug conjugates.
https://pmc.ncbi.nlm.nih.gov/articles/PMC8157321/

This paper supports arylsulfate-PAB self-immolative linker selection and
shows lysosomal arylsulfatase-triggered release.

Decoupling stability and release in disulfide bonds with antibody-small
molecule conjugates. https://pmc.ncbi.nlm.nih.gov/articles/PMC5365059/

This paper supports sterically tuned disulfides and GSH/plasma-thiol
selectivity.

Self-immolative linkers in polymeric delivery systems.
https://pubs.rsc.org/en/content/articlehtml/2011/py/c0py00324g

This review supports PAB-like 1,6-elimination and macromolecular
self-immolative delivery design.

## Computational method support

xTB and CREST:

- CREST is used for conformer-rotamer ensemble sampling.
- GFN2-xTB is used for fast optimization and screening.
- GFN-FF can be used for very large initial models.

CREST repository: https://github.com/crest-lab/crest
xTB docs: https://xtb-docs.readthedocs.io/en/latest/gfnff.html

TURBOMOLE:

- Supports DFT, RI acceleration, geometry optimization, transition-state
  searches, frequency calculations, and COSMO reaction-field calculations.
- Recommended for the production quantum chemistry layer.

Documentation: https://www.turbomole.org/turbomole/turbomole-documentation/
Features: https://www.turbomole.org/turbomole/turbomole-features/

MD:

- GROMACS is recommended for production MD.
- OpenMM can be used for scripted setup, prototyping, and custom analysis.
- ACPYPE/Antechamber or OpenFF can generate small-molecule topologies.

GROMACS: https://www.gromacs.org/about.html
GROMACS force fields:
https://gromacs-manual.biophysics.kth.se/2024.2/reference-manual/functions/force-field.html
OpenMM: https://docs.openmm.org/latest/userguide/application/02_running_sims.html
ACPYPE: https://pmc.ncbi.nlm.nih.gov/articles/PMC3461484/
OpenFF: https://docs.openforcefield.org/en/latest/modelling.html
