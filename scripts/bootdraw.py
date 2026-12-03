import numpy as np, pandas as pd
from pls import PLS
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'docs' / 'data'
OUT = ROOT / 'scripts' / 'output'
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA / 'data_dummy_psn_sempls.csv')
blocks = {"PK": ["PK1","PK2","PK3","PK4"], "PS": ["PS1","PS2","PS3","PS4"], "PM": ["PM1","PM2","PM3"],
 "PH": ["PH1","PH2","PH3","PH4"], "EF": ["EF1","EF2","EF3","EF4"], "NI": ["NI1","NI2","NI3"], "PR": ["PR1","PR2","PR3","PR4"]}
paths = [("PK","NI"),("PS","NI"),("PM","NI"),("PH","NI"),("EF","NI"),("NI","PR"),("EF","PR"),("PH","PR")]
rng = np.random.default_rng(123); out = []
for s in range(5000):
    idx = rng.integers(0, 300, 300)
    r = PLS(df.iloc[idx].reset_index(drop=True), blocks, paths).fit()
    out.append([r["B"].loc[a, b] for a, b in paths])
pd.DataFrame(out, columns=[f"{a}->{b}" for a, b in paths]).to_csv(OUT / 'boot_paths.csv', index=False)
