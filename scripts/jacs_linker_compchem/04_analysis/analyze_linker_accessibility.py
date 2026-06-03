#!/usr/bin/env python3
"""
Analyze linker accessibility descriptors from MD trajectories.

Dependencies:
  - MDAnalysis
  - numpy

Example:
  python analyze_linker_accessibility.py --top md.gro --traj md.xtc --linker-selection "resname LNK" --reactive-selection "name S1 S2 C1 N1" --water-selection "resname SOL and name OW"
"""

import argparse
import csv

import MDAnalysis as mda
import numpy as np
from MDAnalysis.analysis import distances


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--top", required=True)
    parser.add_argument("--traj", required=True)
    parser.add_argument("--linker-selection", required=True)
    parser.add_argument("--reactive-selection", required=True)
    parser.add_argument("--water-selection", default="resname SOL and name OW")
    parser.add_argument("--contact-cutoff", type=float, default=3.5)
    parser.add_argument("--out", default="linker_accessibility.csv")
    args = parser.parse_args()

    u = mda.Universe(args.top, args.traj)
    linker = u.select_atoms(args.linker_selection)
    reactive = u.select_atoms(args.reactive_selection)
    water = u.select_atoms(args.water_selection)

    if len(linker) == 0 or len(reactive) == 0 or len(water) == 0:
        raise SystemExit("One or more selections are empty. Check atom names and residue names.")

    rows = []
    for ts in u.trajectory:
        d = distances.distance_array(reactive.positions, water.positions, box=u.dimensions)
        min_dist = float(np.min(d))
        n_contacts = int(np.sum(d < args.contact_cutoff))
        contact_prob = 1 if n_contacts > 0 else 0
        rows.append({
            "frame": ts.frame,
            "time_ps": float(ts.time),
            "min_water_distance_A": min_dist,
            "water_contacts": n_contacts,
            "contact_binary": contact_prob,
            "linker_rg_A": float(linker.radius_of_gyration()),
        })

    with open(args.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    mean_contacts = np.mean([r["water_contacts"] for r in rows])
    contact_frequency = np.mean([r["contact_binary"] for r in rows])
    print(f"frames,{len(rows)}")
    print(f"mean_water_contacts,{mean_contacts:.3f}")
    print(f"contact_frequency,{contact_frequency:.3f}")
    print(f"wrote,{args.out}")


if __name__ == "__main__":
    main()
