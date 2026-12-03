import numpy as np
import pandas as pd

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'docs' / 'data'
OUT = ROOT / 'scripts' / 'output'
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(20261203)
n = 300
ex = ["PK", "PS", "PM", "PH", "EF"]
R = np.array([
    #  PK    PS    PM    PH    EF
    [1.00, 0.55, 0.30, -0.10, 0.25],
    [0.55, 1.00, 0.30, -0.10, 0.25],
    [0.30, 0.30, 1.00, -0.30, 0.40],
    [-0.10, -0.10, -0.30, 1.00, -0.30],
    [0.25, 0.25, 0.40, -0.30, 1.00],
])
E = rng.multivariate_normal(np.zeros(5), R, n)
L = pd.DataFrame(E, columns=ex)
ni = 0.22 * L.PK + 0.17 * L.PS + 0.28 * L.PM - 0.22 * L.PH + 0.30 * L.EF
L["NI"] = ni + rng.normal(0, np.sqrt(max(1e-3, 1 - ni.var())), n)
L["NI"] = (L.NI - L.NI.mean()) / L.NI.std()
pr = 0.50 * L.NI + 0.17 * L.EF - 0.11 * L.PH
L["PR"] = pr + rng.normal(0, np.sqrt(max(1e-3, 1 - pr.var())), n)
L["PR"] = (L.PR - L.PR.mean()) / L.PR.std()

load = {
    "PK": [0.82, 0.80, 0.78, 0.76],
    "PS": [0.84, 0.81, 0.79, 0.74],
    "PM": [0.83, 0.80, 0.78, 0.36],   # PM4 lemah -> latihan eliminasi
    "PH": [0.80, 0.78, 0.76, 0.73],
    "EF": [0.85, 0.83, 0.80, 0.77],
    "NI": [0.88, 0.86, 0.83],
    "PR": [0.81, 0.79, 0.76, 0.60],   # PR4 0.40-0.70 -> dipertahankan
}
# mean shift per konstruk (Likert 1-5): PH lebih rendah, PS tinggi
center = {"PK": 3.4, "PS": 3.9, "PM": 3.8, "PH": 2.6, "EF": 3.5, "NI": 3.8, "PR": 3.3}
data = {}
for k, ls in load.items():
    for j, lam in enumerate(ls, 1):
        y = lam * L[k] + rng.normal(0, np.sqrt(1 - lam ** 2), n)
        cont = center[k] + 0.95 * y
        data[f"{k}{j}"] = np.clip(np.rint(cont), 1, 5).astype(int)

demo = pd.DataFrame({
    "ID": [f"R{i:03d}" for i in range(1, n + 1)],
    "Umur": np.clip(rng.normal(42, 10, n).round(), 20, 70).astype(int),
    "JK": rng.choice([1, 2], n, p=[0.42, 0.58]),
    "Pendidikan": rng.choice([1, 2, 3, 4], n, p=[0.18, 0.30, 0.37, 0.15]),
    "Wilayah": rng.choice([1, 2], n, p=[0.5, 0.5]),
})
df = pd.concat([demo, pd.DataFrame(data)], axis=1)
df.to_csv(DATA / 'data_dummy_psn_sempls.csv', index=False)
print(df.describe().T.round(2))
