#!/usr/bin/env python3
"""
Create a simple release ranking table from DFT barriers and MD accessibility.

Input CSV columns:
  model_id,deltaG_kcal_mol,accessibility

Output columns add:
  k_relative,score

This is a relative model. It is not an absolute kinetic prediction unless
calibrated against experimental release data.
"""

import argparse
import csv
import math

R_KCAL = 0.00198720425864083
TEMP = 310.0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="release_map.csv")
    args = parser.parse_args()

    rows = []
    with open(args.input, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            dg = float(row["deltaG_kcal_mol"])
            acc = float(row["accessibility"])
            k_rel = math.exp(-dg / (R_KCAL * TEMP))
            score = k_rel * acc
            row["k_relative"] = f"{k_rel:.6e}"
            row["score"] = f"{score:.6e}"
            rows.append(row)

    rows.sort(key=lambda r: float(r["score"]), reverse=True)
    with open(args.output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
