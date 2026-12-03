import numpy as np
import pandas as pd
import semopy
from pls import PLS

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'docs' / 'data'
OUT = ROOT / 'scripts' / 'output'
OUT.mkdir(exist_ok=True)
pd.set_option("display.width", 220)
df = pd.read_csv(DATA / 'data_dummy_psn_sempls.csv')
blocks = {
    "PK": ["PK1", "PK2", "PK3", "PK4"], "PS": ["PS1", "PS2", "PS3", "PS4"],
    "PM": ["PM1", "PM2", "PM3"], "PH": ["PH1", "PH2", "PH3", "PH4"],
    "EF": ["EF1", "EF2", "EF3", "EF4"], "NI": ["NI1", "NI2", "NI3"],
    "PR": ["PR1", "PR2", "PR3", "PR4"],
}
paths = [("PK", "NI"), ("PS", "NI"), ("PM", "NI"), ("PH", "NI"), ("EF", "NI"),
         ("NI", "PR"), ("EF", "PR"), ("PH", "PR")]

# ---------------- CB-SEM CFA ----------------
def cfa(bl, label):
    desc = "\n".join(f"{k} =~ " + " + ".join(v) for k, v in bl.items())
    mod = semopy.Model(desc)
    mod.fit(df, obj="MLW")
    st = semopy.calc_stats(mod).T
    est = mod.inspect(std_est=True)
    load = est[est.op == "~"][["lval", "rval", "Est. Std"]]
    print("=====", label)
    print(st.loc[["DoF", "chi2", "chi2 p-value", "CFI", "TLI", "RMSEA", "GFI", "AGFI"]].round(3).T)
    # SRMR
    X = df[[i for v in bl.values() for i in v]]
    S = X.corr().values
    Sig = mod.calc_sigma()[0]
    obs = mod.vars["observed"]
    Sig = pd.DataFrame(Sig, index=obs, columns=obs).loc[X.columns, X.columns].values
    d = np.sqrt(np.diag(Sig))
    Sig = Sig / np.outer(d, d)
    tri = np.tril_indices(len(S), -1)
    p = len(S)
    srmr = np.sqrt(np.sum((S[tri] - Sig[tri]) ** 2) / (p * (p + 1) / 2))
    print("SRMR", round(srmr, 3))
    print(load.round(3).to_string())
    return load

b0 = dict(blocks); b0["PM"] = ["PM1", "PM2", "PM3", "PM4"]
cfa(b0, "CFA awal (31 item)")
l1 = cfa(blocks, "CFA akhir (30 item, tanpa PM4)")
# CR / AVE dari loading terstandar CFA
for k, v in blocks.items():
    lam = l1[l1.lval.isin(v)]["Est. Std"].values
    cr = lam.sum() ** 2 / (lam.sum() ** 2 + (1 - lam ** 2).sum())
    print(k, "CR", round(cr, 3), "AVE", round((lam ** 2).mean(), 3))

# ---------------- PLSpredict ----------------
rng = np.random.default_rng(7)
exo = ["PK", "PS", "PM", "PH", "EF"]
xind = [i for k in exo for i in blocks[k]]
yind = blocks["NI"] + blocks["PR"]
n = len(df)
sse_pls = pd.Series(0.0, index=yind); sse_lm = sse_pls.copy(); sse_mean = sse_pls.copy()
sae_pls = sse_pls.copy(); sae_lm = sse_pls.copy()
cnt = 0
for rep in range(10):
    folds = np.array_split(rng.permutation(n), 10)
    for f in folds:
        tr = df.drop(index=f).reset_index(drop=True); te = df.loc[f]
        m = PLS(tr, blocks, paths); r = m.fit()
        mu = tr[xind + yind].mean(); sd = tr[xind + yind].std(ddof=1)
        Zx = (te[xind] - mu[xind]) / sd[xind]
        # LV scores of exogenous constructs (scale with training composite sd)
        lv = {}
        for k in exo:
            ztr = ((tr[blocks[k]] - mu[blocks[k]]) / sd[blocks[k]]).values @ r["w"][k]
            lv[k] = (Zx[blocks[k]].values @ r["w"][k] - ztr.mean()) / ztr.std(ddof=1)
        B = r["B"]
        ni = sum(B.loc[k, "NI"] * lv[k] for k in exo)
        pr = B.loc["NI", "PR"] * ni + B.loc["EF", "PR"] * lv["EF"] + B.loc["PH", "PR"] * lv["PH"]
        lvhat = {"NI": ni, "PR": pr}
        for k in ["NI", "PR"]:
            for j, i in enumerate(blocks[k]):
                yhat = mu[i] + sd[i] * r["load"][k][j] * lvhat[k]
                sse_pls[i] += np.sum((te[i] - yhat) ** 2); sae_pls[i] += np.sum(np.abs(te[i] - yhat))
                sse_mean[i] += np.sum((te[i] - mu[i]) ** 2)
                Xtr = np.column_stack([np.ones(len(tr)), tr[xind].values])
                bb = np.linalg.lstsq(Xtr, tr[i].values, rcond=None)[0]
                ylm = np.column_stack([np.ones(len(te)), te[xind].values]) @ bb
                sse_lm[i] += np.sum((te[i] - ylm) ** 2); sae_lm[i] += np.sum(np.abs(te[i] - ylm))
N = n * 10
res = pd.DataFrame({
    "Q2predict": 1 - sse_pls / sse_mean,
    "RMSE_PLS": np.sqrt(sse_pls / N), "MAE_PLS": sae_pls / N,
    "RMSE_LM": np.sqrt(sse_lm / N), "MAE_LM": sae_lm / N,
})
res["PLS<LM (RMSE)"] = res.RMSE_PLS < res.RMSE_LM
print(res.round(3))
