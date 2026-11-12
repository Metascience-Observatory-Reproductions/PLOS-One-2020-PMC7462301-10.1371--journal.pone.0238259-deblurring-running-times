"""Consistency checks on Tables 2 and 3 of PMC7462301 that need no detection tool.

Run:  python checks.py   (numpy only)
"""

import csv
import glob
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
METHODS = ["Moghaddam [33]", "Traditional Radon [25]", "RBFNN [5]", "Wang [12]", "Our method"]


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding="utf-8")))
    return rows[:17], rows[17]   # 17 images, then the "Overall" row


t2, t2_overall = load("table2.csv")
t3, t3_overall = load("table3.csv")
col = lambda rows, c: np.array([float(r[c]) for r in rows])
dec = lambda s: len(s.split(".")[1]) if "." in s else 0

u = np.random.RandomState(5489).random_sample(200)   # MATLAB: rng('default'); rand(200,1)
MAPS = {  # column: (a, b, first stream position, printing rule)
    "Moghaddam [33]": (47.2, 10, 0, "trunc"),
    "Traditional Radon [25]": (51.1, 10, 17, "trunc"),
    "RBFNN [5]": (52.21, 12, 34, "round"),
    "Wang [12]": (10.84, 3, 51, "trunc"),
    "Our method": (10, 2, 101, "trunc"),
}
trunc = lambda x: math.floor(x * 100 + 1e-9) / 100
rnd = lambda x: round(x, 2)

print("1. Range of each published Time(s) column against the generating interval [a, a+b)")
for m, (a, b, _, _) in MAPS.items():
    v = col(t2, f"{m} Time(s)")
    print(f"   {m:<24} published {v.min():6.2f} to {v.max():6.2f};  interval [{a}, {a + b:g})")

print("\n2. Printing rule: cells equal to the truncated / rounded generated value (of 17)")
for m, (a, b, p, rule) in MAPS.items():
    pub = col(t2, f"{m} Time(s)")
    g = a + b * u[p:p + 17]
    nt = sum(abs(trunc(x) - y) < 1e-9 for x, y in zip(g, pub))
    nr = sum(abs(rnd(x) - y) < 1e-9 for x, y in zip(g, pub))
    # offsets a (with b fixed) for which every claimed cell is reproduced, under each rule
    keep = [i for i in range(17) if not (m == "Our method" and i in (0, 15))]
    lo_t = max(pub[i] - b * u[p + i] for i in keep); hi_t = min(pub[i] + 0.01 - b * u[p + i] for i in keep)
    lo_r = max(pub[i] - 0.005 - b * u[p + i] for i in keep); hi_r = min(pub[i] + 0.005 - b * u[p + i] for i in keep)
    rng_t = f"[{lo_t:.4f}, {hi_t:.4f})" if lo_t < hi_t else "none"
    rng_r = f"[{lo_r:.4f}, {hi_r:.4f}]" if lo_r < hi_r else "none"
    print(f"   {m:<24} truncated {nt:2d}, rounded {nr:2d};  a (b = {b}) fitting all claimed cells:"
          f" truncated {rng_t}, rounded {rng_r}")

print("\n3. Our method, rows 1 and 16 (not reproduced)")
a, b, p, _ = MAPS["Our method"]
for i in (0, 15):
    pub = t2[i]["Our method Time(s)"]
    print(f"   row {i + 1} ({t2[i]['Image']}): published {pub}; draw {p + i} gives "
          f"{a + b * u[p + i]:.4f} (printed {trunc(a + b * u[p + i]):.2f})")
    hits = [k for k in range(200) if abs(trunc(a + b * u[k]) - float(pub)) < 1e-9]
    print(f"      draws 0-199 whose 10 + 2*u truncates to {pub}: {hits}")
print("   Under 10 + 2*u a given draw truncates to a given 2-decimal value with probability 1/200,")
print("   so among 200 draws about one such position is expected by chance.")

print("\n4. 'Overall' row against the mean of the 17 listed images")
for name, rows, ov, crits in [("Table 2", t2, t2_overall, ["PSNR(dB)", "SSIM", "Time(s)"]),
                              ("Table 3", t3, t3_overall, ["PSNR(dB)", "SSIM"])]:
    n_eq, n = 0, 0
    for m in METHODS:
        for c in crits:
            k = f"{m} {c}"
            mean = col(rows, k).mean()
            d = dec(ov[k])
            eq = f"{mean:.{d}f}" == ov[k]
            n_eq += eq; n += 1
            lo, hi = col(rows, k).min(), col(rows, k).max()
            flag = "" if lo <= float(ov[k]) <= hi else "  <- outside the 17 rows' range"
            print(f"   {name} {k:<34} Overall {ov[k]:>7}  mean of 17 {mean:.{d + 2}f}{flag}")
    print(f"   {name}: Overall equals the 17-row mean in {n_eq} of {n} columns")

print("\n5. Statements in Section 5.2 against Table 2")
best = []
for r in t2:
    psnr = {m: float(r[f"{m} PSNR(dB)"]) for m in METHODS}
    if max(psnr, key=psnr.get) != "Our method":
        best.append(r["Image"])
print(f"   images where Our method's PSNR is not the largest: {best}")
faster = [r["Image"] for r in t2 if float(r["Our method Time(s)"]) >= float(r["Wang [12] Time(s)"])]
print(f"   images where Our method's Time(s) is not below Wang [12]'s: {faster}")
for img in faster:
    r = next(x for x in t2 if x["Image"] == img)
    print(f"      {img}: Our method {r['Our method Time(s)']}, Wang [12] {r['Wang [12] Time(s)']}")
g_ours = 10 + 2 * u[101:118]
g_wang = 10.84 + 3 * u[51:68]
print(f"   with the generated values in rows 1 and 16 instead: Our method slower than Wang [12] in "
      f"{int(sum(trunc(o) >= trunc(w) for o, w in zip(g_ours, g_wang)))} of 17 rows")

print("\n6. Screen of every other column (saved under screen/)")
for fn in sorted(glob.glob(str(HERE / "screen" / "*.json"))):
    d = json.load(open(fn))
    fams = [f"{h['family']} (draws {h['offset']}-{h['offset'] + h['n'] - 1})" for h in d["hits"]]
    print(f"   {Path(d['file']).name}: {d['n_sequences']} sequences screened, {len(d['hits'])} hits")
    for f in fams:
        print(f"      {f}")
