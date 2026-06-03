#!/usr/bin/env python3
"""
Extract final TURBOMOLE energies from ridft/jobex logs.

Usage:
  python extract_tm_energy.py tm_* > tm_energies.csv
"""

import argparse
import re
from pathlib import Path


PATTERNS = [
    re.compile(r"\|\s+total energy\s+=\s+(-?\d+\.\d+)"),
    re.compile(r"total energy\s+=\s+(-?\d+\.\d+)"),
    re.compile(r"Final .* energy\s*:\s*(-?\d+\.\d+)"),
]


def find_energy(path: Path):
    candidates = ["energy", "ridft.out", "job.last", "jobex.log"]
    for name in candidates:
        file = path / name
        if not file.exists():
            continue
        text = file.read_text(errors="ignore")
        vals = []
        for pat in PATTERNS:
            vals.extend(float(m.group(1)) for m in pat.finditer(text))
        if vals:
            return vals[-1]
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dirs", nargs="+")
    args = parser.parse_args()
    print("system,energy_hartree")
    for d in args.dirs:
        path = Path(d)
        e = find_energy(path)
        print(f"{path.name},{'' if e is None else e}")


if __name__ == "__main__":
    main()
