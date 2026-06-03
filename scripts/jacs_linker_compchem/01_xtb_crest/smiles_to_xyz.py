#!/usr/bin/env python3
"""
Convert model_set.csv SMILES entries to initial XYZ files.

Dependencies:
  - RDKit Python package

Usage:
  python smiles_to_xyz.py --csv ../../../reports/jacs_linker_compchem/02_model_library/model_set.csv --out models_xyz

The generated XYZ files are only starting structures. Inspect chemistry before
production calculations.
"""

import argparse
import csv
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--max-attempts", type=int, default=1000)
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(args.csv, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            model_id = row["model_id"]
            smiles = row["smiles"]
            mol = Chem.MolFromSmiles(smiles)
            if mol is None:
                print(f"SKIP {model_id}: invalid SMILES")
                continue
            mol = Chem.AddHs(mol)
            status = AllChem.EmbedMolecule(mol, maxAttempts=args.max_attempts, randomSeed=20260603)
            if status != 0:
                print(f"SKIP {model_id}: embedding failed")
                continue
            AllChem.MMFFOptimizeMolecule(mol, maxIters=500)

            conf = mol.GetConformer()
            xyz_path = out_dir / f"{model_id}.xyz"
            with open(xyz_path, "w", encoding="utf-8") as out:
                out.write(f"{mol.GetNumAtoms()}\n{model_id} generated from SMILES\n")
                for atom in mol.GetAtoms():
                    pos = conf.GetAtomPosition(atom.GetIdx())
                    out.write(f"{atom.GetSymbol():2s} {pos.x:14.8f} {pos.y:14.8f} {pos.z:14.8f}\n")
            print(f"WROTE {xyz_path}")


if __name__ == "__main__":
    main()
