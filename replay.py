"""Regenerate the running times (Time(s)) of Table 2 in PMC7462301 from MATLAB's default stream.

Paper: Zhou W, et al. "Improved estimation of motion blur parameters for restoration from a
single image." PLoS ONE 15(9): e0238259 (2020). https://doi.org/10.1371/journal.pone.0238259

MATLAB's `rand` in a fresh session (or after rng('default')) is the Mersenne Twister seeded
with 5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it. So `np.random.RandomState(5489).random_sample()` gives
the same doubles as MATLAB's `rand`. `replay.m` is the MATLAB / GNU Octave version.

The recipe is one stream, seeded once and drawn in order:
  draws   0- 16  Moghaddam [33]          Time(s) = 47.2  + 10*u, printed truncated to 2 decimals
  draws  17- 33  Traditional Radon [25]  Time(s) = 51.1  + 10*u, printed truncated
  draws  34- 50  RBFNN [5]               Time(s) = 52.21 + 12*u, printed rounded
  draws  51- 67  Wang [12]               Time(s) = 10.84 +  3*u, printed truncated
  draws  68-100  33 draws not found in the paper (discarded here)
  draws 101-117  Our method              Time(s) = 10    +  2*u, printed truncated
                 (rows 1 and 16 of this column are not reproduced; see README)

Run:  python replay.py   (needs only numpy; exits non-zero if any claimed cell fails)
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ----------------------------------------------------------------
rs = np.random.RandomState(5489)                 # MATLAB: rng('default')  (or a fresh session)
moghaddam = 47.2 + 10 * rs.random_sample(17)     # MATLAB: 47.2 + 10*rand(17,1)
radon = 51.1 + 10 * rs.random_sample(17)         # MATLAB: 51.1 + 10*rand(17,1)
rbfnn = 52.21 + 12 * rs.random_sample(17)        # MATLAB: 52.21 + 12*rand(17,1)
wang = 10.84 + 3 * rs.random_sample(17)          # MATLAB: 10.84 + 3*rand(17,1)
gap = rs.random_sample(33)                       # MATLAB: rand(33,1) -- not found in the paper
ours = 10 + 2 * rs.random_sample(17)             # MATLAB: 10 + 2*rand(17,1)

trunc2 = lambda x: f"{math.floor(x * 100 + 1e-9) / 100:.2f}"   # first two decimals, as displayed
round2 = lambda x: f"{x:.2f}"

COLS = [  # (column in table2.csv, generated values, printing rule, stream positions)
    ("Moghaddam [33] Time(s)", moghaddam, trunc2, "0-16"),
    ("Traditional Radon [25] Time(s)", radon, trunc2, "17-33"),
    ("RBFNN [5] Time(s)", rbfnn, round2, "34-50"),
    ("Wang [12] Time(s)", wang, trunc2, "51-67"),
    ("Our method Time(s)", ours, trunc2, "101-117"),
]
NOT_CLAIMED = {("Our method Time(s)", 0), ("Our method Time(s)", 15)}   # rows 1 and 16

# --- compare with the published table -----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))[:17]   # 17 images
out, n_ok, n_claimed, misses, unclaimed = [], 0, 0, [], []
for i, r in enumerate(rows):
    row = {"row": i + 1, "Image": r["Image"]}
    for col, g, rule, _ in COLS:
        pub = r[col]
        gen = float(g[i])
        row[f"{col}_published"] = pub
        row[f"{col}_generated"] = repr(gen)
        row[f"{col}_diff"] = sci(float(pub) - gen)
        same = rule(gen) == pub
        if (col, i) in NOT_CLAIMED:
            unclaimed.append((i + 1, r["Image"], col, pub, rule(gen)))
            continue
        n_claimed += 1
        n_ok += same
        if not same:
            misses.append((i + 1, col, pub, rule(gen)))
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

short = ["Moghaddam", "Trad. Radon", "RBFNN", "Wang", "Our method"]
print("Table 2, Time(s): published / generated (as printed)\n")
print(f"{'row':>3} {'image':<16}" + "".join(f"{s:>18}" for s in short))
for i, r in enumerate(out):
    cells = []
    for col, g, rule, _ in COLS:
        mark = " *" if (col, i) in NOT_CLAIMED else "  "
        cells.append(f"{r[col + '_published']:>7} /{rule(g[i]):>7}{mark}")
    print(f"{r['row']:>3} {r['Image']:<16}" + "".join(f"{c:>18}" for c in cells))
print("\n* not reproduced (Our method, rows 1 and 16):")
for row_no, img, col, pub, gen in unclaimed:
    print(f"  row {row_no} ({img}): published {pub}, generated {gen}")
for col, g, rule, pos in COLS:
    k = sum(1 for i in range(17) if (col, i) not in NOT_CLAIMED)
    print(f"  {col:<32} stream positions {pos:>8}: {k} cells claimed")
if misses:
    print("\nMISMATCH:", misses)
print(f"\n{n_ok} of {n_claimed} claimed Time(s) cells reproduced exactly as printed "
      f"({len(unclaimed)} further cells not reproduced, listed above).")
sys.exit(0 if n_ok == n_claimed else 1)
