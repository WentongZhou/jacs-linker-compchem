#!/usr/bin/env bash
set -euo pipefail

cat <<'MSG'
Relaxed scan template for a cleavage coordinate.

This script is a placeholder because TURBOMOLE scan setup depends on atom
numbering and local control-file conventions. Recommended workflow:

1. Generate reactant coord with x2t.
2. Use define to set method/basis/charge.
3. Add internal coordinate or constrain distance manually.
4. Run jobex at each fixed distance.
5. Use highest-energy structure as initial TS guess.
6. Run statpt or local TS optimizer.

Example scan coordinates:
  Hydrazone: C=N elongation, water-O to imine-C approach.
  Oxime: C=N elongation, water-O to oxime-C approach.
  Orthoester: C-O cleavage.
  Disulfide: S(nuc)-S(linker) approach and S-S cleavage.
  PAB: benzylic C-O cleavage and quinone methide formation.
MSG
