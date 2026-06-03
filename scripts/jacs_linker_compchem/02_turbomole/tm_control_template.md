# TURBOMOLE Setup Template

This directory contains shell templates. TURBOMOLE setup is usually interactive
through `define`, so the exact control file should be generated per structure.

Recommended baseline:

1. Convert XYZ to TURBOMOLE coord:
   `x2t structure.xyz > coord`

2. Run `define` interactively:
   - load coord
   - assign basis: def2-SVP for screening, def2-TZVP for production
   - choose DFT functional: r2SCAN, BP86, PBE0, or other installed functional
   - enable RI if available
   - enable dispersion correction if available in local TURBOMOLE version
   - set charge and multiplicity
   - enable COSMO for water sensitivity tests

3. Optimization:
   `jobex -ri -c 200`

4. Frequency:
   `aoforce > aoforce.log`

5. Single-point refinement:
   modify basis/functional in `control`, then run `ridft`.

Transition-state searches:

- Generate a scanned structure first.
- Use `statpt` in TS mode when available in the local TURBOMOLE installation.
- Confirm exactly one imaginary frequency by `aoforce`.
