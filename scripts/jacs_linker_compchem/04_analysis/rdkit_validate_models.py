#!/usr/bin/env python3
"""Validate linker model SMILES with RDKit and generate a visual report."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import Descriptors, Draw, rdMolDescriptors


def read_models(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def validate_row(row: dict[str, str]) -> dict[str, str]:
    smiles = row["smiles"].strip()
    result = {
        "model_id": row["model_id"],
        "linker_class": row["linker_class"],
        "role": row["role"],
        "input_smiles": smiles,
        "valid": "no",
        "canonical_smiles": "",
        "formula": "",
        "mol_weight": "",
        "heavy_atoms": "",
        "formal_charge": "",
        "ring_count": "",
        "hetero_atoms": "",
        "warnings": "",
    }

    mol = Chem.MolFromSmiles(smiles, sanitize=True)
    if mol is None:
        result["warnings"] = "RDKit failed to parse/sanitize SMILES"
        return result

    canonical = Chem.MolToSmiles(mol, canonical=True)
    formal_charge = Chem.GetFormalCharge(mol)
    declared_charge = int(row.get("charge", "0") or 0)
    warnings: list[str] = []
    if formal_charge != declared_charge:
        warnings.append(f"formal charge {formal_charge} != declared charge {declared_charge}")
    if row["model_id"].startswith("PD_"):
        warnings.append("placeholder chemistry: redraw exact pyridazinedione model before production")
    if row["model_id"].startswith("OXI_03"):
        warnings.append("connectivity should be manually checked against intended oxime ether payload mimic")

    result.update(
        {
            "valid": "yes",
            "canonical_smiles": canonical,
            "formula": rdMolDescriptors.CalcMolFormula(mol),
            "mol_weight": f"{Descriptors.MolWt(mol):.3f}",
            "heavy_atoms": str(mol.GetNumHeavyAtoms()),
            "formal_charge": str(formal_charge),
            "ring_count": str(rdMolDescriptors.CalcNumRings(mol)),
            "hetero_atoms": str(sum(1 for atom in mol.GetAtoms() if atom.GetAtomicNum() not in (1, 6))),
            "warnings": "; ".join(warnings),
        }
    )
    return result


def mol_label(row: dict[str, str]) -> str:
    return f"{row['model_id']}\n{row['linker_class']}"


def draw_figures(rows: list[dict[str, str]], out_dir: Path) -> None:
    figure_dir = out_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)

    valid_rows = [row for row in rows if row["valid"] == "yes"]
    mols = [Chem.MolFromSmiles(row["canonical_smiles"]) for row in valid_rows]
    legends = [mol_label(row) for row in valid_rows]
    overview = Draw.MolsToGridImage(
        mols,
        molsPerRow=4,
        subImgSize=(420, 300),
        legends=legends,
        useSVG=False,
    )
    overview.save(figure_dir / "model_overview.png")
    overview_svg = Draw.MolsToGridImage(
        mols,
        molsPerRow=4,
        subImgSize=(420, 300),
        legends=legends,
        useSVG=True,
    )
    (figure_dir / "model_overview.svg").write_text(overview_svg, encoding="utf-8")

    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in valid_rows:
        grouped[row["linker_class"]].append(row)

    for linker_class, class_rows in grouped.items():
        class_mols = [Chem.MolFromSmiles(row["canonical_smiles"]) for row in class_rows]
        class_legends = [row["model_id"] for row in class_rows]
        image = Draw.MolsToGridImage(
            class_mols,
            molsPerRow=3,
            subImgSize=(420, 300),
            legends=class_legends,
            useSVG=False,
        )
        image.save(figure_dir / f"{linker_class}.png")
        svg = Draw.MolsToGridImage(
            class_mols,
            molsPerRow=3,
            subImgSize=(420, 300),
            legends=class_legends,
            useSVG=True,
        )
        (figure_dir / f"{linker_class}.svg").write_text(svg, encoding="utf-8")


def write_csv(rows: list[dict[str, str]], out_path: Path) -> None:
    fieldnames = list(rows[0].keys()) if rows else []
    with out_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_report(rows: list[dict[str, str]], out_path: Path) -> None:
    valid_count = sum(row["valid"] == "yes" for row in rows)
    warning_rows = [row for row in rows if row["warnings"]]
    invalid_rows = [row for row in rows if row["valid"] != "yes"]
    classes = sorted({row["linker_class"] for row in rows})

    lines = [
        "# RDKit Model Validation Report",
        "",
        "Input: `reports/jacs_linker_compchem/02_model_library/model_set.csv`",
        "",
        "## Summary",
        "",
        f"- RDKit-valid models: {valid_count}/{len(rows)}",
        f"- Invalid models: {len(invalid_rows)}",
        f"- Models with warnings: {len(warning_rows)}",
        f"- Linker classes: {', '.join(classes)}",
        "",
        "## Overview Figure",
        "",
        "![Model overview](figures/model_overview.svg)",
        "",
        "## Class Figures",
        "",
    ]

    for linker_class in classes:
        lines.extend(
            [
                f"### {linker_class}",
                "",
                f"![{linker_class}](figures/{linker_class}.svg)",
                "",
            ]
        )

    lines.extend(["## Validation Table", ""])
    lines.append("| model_id | class | valid | formula | MW | charge | canonical SMILES | warnings |")
    lines.append("|---|---|---:|---|---:|---:|---|---|")
    for row in rows:
        lines.append(
            "| {model_id} | {linker_class} | {valid} | {formula} | {mol_weight} | {formal_charge} | `{canonical_smiles}` | {warnings} |".format(
                **row
            )
        )

    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- All `valid=yes` molecules passed RDKit parsing and sanitization, so they are usable as first-pass xTB/DFT/MD fragment models.",
            "- Warnings indicate chemistry that is intentionally approximate or needs manual redrawing before production calculations.",
            "- This check does not prove reaction templates, protonation states, or polymer attachment chemistry are chemically optimal; it only validates the current SMILES model layer.",
            "",
        ]
    )
    out_path.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    raw_rows = read_models(args.input)
    results = [validate_row(row) for row in raw_rows]
    write_csv(results, args.output_dir / "rdkit_validation.csv")
    draw_figures(results, args.output_dir)
    write_report(results, args.output_dir / "rdkit_validation_report.md")


if __name__ == "__main__":
    main()
