import numpy as np
import pandas as pd
from pls import PLS, std

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'docs' / 'data'
OUT = ROOT / 'scripts' / 'output'
OUT.mkdir(exist_ok=True)
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 30)
rng = np.random.default_rng(123)
df = pd.read_csv(DATA / 'data_dummy_psn_sempls.csv')
blocks = {
    "PK": ["PK1", "PK2", "PK3", "PK4"], "PS": ["PS1", "PS2", "PS3", "PS4"],
    "PM": ["PM1", "PM2", "PM3"], "PH": ["PH1", "PH2", "PH3", "PH4"],
    "EF": ["EF1", "EF2", "EF3", "EF4"], "NI": ["NI1", "NI2", "NI3"],
    "PR": ["PR1", "PR2", "PR3", "PR4"],
}
paths = [("PK", "NI"), ("PS", "NI"), ("PM", "NI"), ("PH", "NI"), ("EF", "NI"),
         ("NI", "PR"), ("EF", "PR"), ("PH", "PR")]


def vif(X):
    X = np.asarray(X)
    out = []
    for j in range(X.shape[1]):
        y = X[:, j]
        o = np.delete(X, j, 1)
        o1 = np.column_stack([np.ones(len(o)), o])
        b = np.linalg.lstsq(o1, y, rcond=None)[0]
        r2 = 1 - np.sum((y - o1 @ b) ** 2) / np.sum((y - y.mean()) ** 2)
        out.append(1 / (1 - r2))
    return out


def report(m, r, name, boot=5000, ind_paths=None):
    print("=" * 20, name, "iter", m.iter)
    # outer loadings & weights
    for k in m.lvs:
        print(k, "load", r["load"][k].round(3), "w", (r["w"][k] / 1).round(3),
              "VIFouter", np.round(vif(m.X[m.blocks[k]]), 3) if len(m.blocks[k]) > 1 else "")
    q = m.quality(r)
    print(q.round(3))
    Y = r["Y"]
    FL = Y.corr()
    for k in q.index:
        FL.loc[k, k] = np.sqrt(q.loc[k, "AVE"])
    print("Fornell-Larcker\n", FL.round(3))
    print("HTMT\n", m.htmt().round(3))
    # cross loadings check
    cl = pd.DataFrame({k: [np.corrcoef(m.X[i], Y[k])[0, 1] for i in m.X.columns] for k in m.lvs}, index=m.X.columns)
    bad = [i for i in cl.index if cl.loc[i].idxmax() != [k for k in m.lvs if i in m.blocks[k]][0]]
    print("cross-loading violations:", bad)
    print("R2", {k: round(v, 3) for k, v in r["R2"].items()})
    n = len(Y)
    for k, v in r["R2"].items():
        p = int(r["B"][k].ne(0).sum())
        print(" adjR2", k, round(1 - (1 - v) * (n - 1) / (n - p - 1), 3))
    # inner VIF and f2
    for j in [k for k in m.lvs if k in r["R2"]]:
        preds = list(r["B"].index[r["B"][j] != 0])
        vv = vif(Y[preds])
        f2 = {}
        for p in preds:
            others = [x for x in preds if x != p]
            b = np.linalg.lstsq(Y[others].values, Y[j].values, rcond=None)[0]
            r2ex = 1 - np.sum((Y[j] - Y[others].values @ b) ** 2) / np.sum(Y[j] ** 2)
            f2[p] = (r["R2"][j] - r2ex) / (1 - r["R2"][j])
        print(" ->", j, "VIFinner", dict(zip(preds, np.round(vv, 3))), "f2", {a: round(b, 3) for a, b in f2.items()})
    print("SRMR", round(m.srmr(r), 3))
    # bootstrap
    est = {f"{a}->{b}": r["B"].loc[a, b] for a, b in m.paths}
    ind = ind_paths or []
    for a, mid, b in ind:
        est[f"{a}->{mid}->{b}"] = r["B"].loc[a, mid] * r["B"].loc[mid, b]
    W = {}
    for k in m.lvs:
        if m.modes[k] == "B":
            for i, ii in enumerate(m.blocks[k]):
                est[f"w {ii}->{k}"] = r["w"][k][i]
                est[f"l {ii}->{k}"] = r["load"][k][i]
    htmt_pairs = {}
    H = m.htmt()
    for a in H.index:
        for b in H.columns:
            if not np.isnan(H.loc[a, b]):
                htmt_pairs[f"HTMT {a}-{b}"] = H.loc[a, b]
    draws = {k: [] for k in list(est) + list(htmt_pairs)}
    X0 = m.X
    raw = df
    for s in range(boot):
        idx = rng.integers(0, n, n)
        mb = PLS(raw.iloc[idx].reset_index(drop=True), m.blocks, m.paths, m.modes)
        rb = mb.fit()
        for a, b in m.paths:
            draws[f"{a}->{b}"].append(rb["B"].loc[a, b])
        for a, mid, b in ind:
            draws[f"{a}->{mid}->{b}"].append(rb["B"].loc[a, mid] * rb["B"].loc[mid, b])
        for k in m.lvs:
            if m.modes[k] == "B":
                for i, ii in enumerate(m.blocks[k]):
                    draws[f"w {ii}->{k}"].append(rb["w"][k][i])
                    draws[f"l {ii}->{k}"].append(rb["load"][k][i])
        Hb = mb.htmt()
        for key in htmt_pairs:
            a, b = key[5:].split("-")
            draws[key].append(Hb.loc[a, b])
    rows = []
    allest = {**est, **htmt_pairs}
    for k, v in allest.items():
        d = np.array(draws[k])
        se = d.std(ddof=1)
        t = v / se
        from scipy.stats import t as tdist
        p = 2 * (1 - tdist.cdf(abs(t), boot - 1))
        lo, hi = np.percentile(d, [2.5, 97.5])
        rows.append([k, v, d.mean(), se, t, p, lo, hi])
    out = pd.DataFrame(rows, columns=["rel", "O", "M", "SD", "t", "p", "2.5%", "97.5%"]).set_index("rel")
    print(out.round(3))
    return out


# ---------- Standard model, PM4 included (measurement only) ----------
b0 = dict(blocks); b0["PM"] = ["PM1", "PM2", "PM3", "PM4"]
m0 = PLS(df, b0, paths); r0 = m0.fit()
print("INITIAL PM loadings", r0["load"]["PM"].round(3)); print(m0.quality(r0).round(3).loc["PM"])

# ---------- Final standard model ----------
m = PLS(df, blocks, paths); r = m.fit()
ind = [("PK", "NI", "PR"), ("PS", "NI", "PR"), ("PM", "NI", "PR"), ("PH", "NI", "PR"), ("EF", "NI", "PR")]
out = report(m, r, "STANDARD (stage 1)", ind_paths=ind)
# total effects
B = r["B"]
for x in ["PK", "PS", "PM", "PH", "EF"]:
    print("total", x, "->PR", round(B.loc[x, "PR"] + B.loc[x, "NI"] * B.loc["NI", "PR"], 3))
r["Y"].to_csv(OUT / 'lv_scores_stage1.csv', index=False)

# ---------- HOC stage 2 (disjoint): PA formative from PK, PS scores ----------
df2 = df.copy()
df2["PK_LVS"] = r["Y"]["PK"].values
df2["PS_LVS"] = r["Y"]["PS"].values
blocks2 = {"PA": ["PK_LVS", "PS_LVS"], "PM": blocks["PM"], "PH": blocks["PH"], "EF": blocks["EF"],
           "NI": blocks["NI"], "PR": blocks["PR"]}
paths2 = [("PA", "NI"), ("PM", "NI"), ("PH", "NI"), ("EF", "NI"), ("NI", "PR"), ("EF", "PR"), ("PH", "PR")]
modes2 = {k: "A" for k in blocks2}; modes2["PA"] = "B"
m2 = PLS(df2, blocks2, paths2, modes2); r2 = m2.fit()
df_save = df
df = df2
ind2 = [("PA", "NI", "PR"), ("PM", "NI", "PR"), ("PH", "NI", "PR"), ("EF", "NI", "PR")]
out2 = report(m2, r2, "HOC stage 2 (PA formative)", ind_paths=ind2)
print("corr PK_LVS PS_LVS", round(np.corrcoef(df2.PK_LVS, df2.PS_LVS)[0, 1], 3))
df2[["ID", "PK_LVS", "PS_LVS"]].to_csv(OUT / 'lv_scores_PK_PS.csv', index=False)
