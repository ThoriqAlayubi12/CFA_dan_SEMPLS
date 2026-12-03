"""Minimal PLS-SEM engine (Mode A, path weighting) mirroring SmartPLS defaults."""
import numpy as np
import pandas as pd


def std(x):
    return (x - x.mean(0)) / x.std(0, ddof=1)


class PLS:
    def __init__(self, data, blocks, paths, modes=None):
        # blocks: {LV: [indicators]}, paths: list of (from, to)
        self.blocks = blocks
        self.lvs = list(blocks)
        self.paths = paths
        self.modes = modes or {k: "A" for k in blocks}
        self.X = std(data[[i for b in blocks.values() for i in b]].astype(float))
        L = len(self.lvs)
        self.D = np.zeros((L, L))
        for a, b in paths:
            self.D[self.lvs.index(a), self.lvs.index(b)] = 1

    def fit(self, X=None, tol=1e-7, maxit=3000):
        X = self.X if X is None else X
        lvs, blocks = self.lvs, self.blocks
        w = {k: np.ones(len(blocks[k])) for k in lvs}
        n = len(X)

        def scores(w):
            S = np.column_stack([X[blocks[k]].values @ w[k] for k in lvs])
            return std(S)

        for it in range(maxit):
            Y = scores(w)
            R = np.corrcoef(Y, rowvar=False)
            E = np.zeros_like(R)
            for j in range(len(lvs)):
                preds = np.where(self.D[:, j] == 1)[0]
                succ = np.where(self.D[j, :] == 1)[0]
                for i in succ:
                    E[i, j] = R[i, j]
                if len(preds):
                    b = np.linalg.lstsq(Y[:, preds], Y[:, j], rcond=None)[0]
                    for k, p in enumerate(preds):
                        E[p, j] = b[k]
            Z = Y @ E
            neww = {}
            for j, k in enumerate(lvs):
                xb = X[blocks[k]].values
                if self.modes[k] == "A":
                    nw = xb.T @ Z[:, j] / n
                else:
                    nw = np.linalg.lstsq(xb, Z[:, j], rcond=None)[0]
                s = np.std(xb @ nw, ddof=1)
                neww[k] = nw / s
            diff = max(np.max(np.abs(neww[k] - w[k])) for k in lvs)
            w = neww
            if diff < tol:
                break
        Y = scores(w)
        self.iter = it + 1
        res = {"w": w, "Y": pd.DataFrame(Y, columns=lvs, index=X.index)}
        # loadings
        load = {}
        for k in lvs:
            load[k] = np.array([np.corrcoef(X[i], res["Y"][k])[0, 1] for i in blocks[k]])
        res["load"] = load
        # path coefs and R2
        B = pd.DataFrame(0.0, index=lvs, columns=lvs)
        R2 = {}
        for j, k in enumerate(lvs):
            preds = [lvs[p] for p in np.where(self.D[:, j] == 1)[0]]
            if preds:
                b = np.linalg.lstsq(res["Y"][preds].values, res["Y"][k].values, rcond=None)[0]
                B.loc[preds, k] = b
                yhat = res["Y"][preds].values @ b
                R2[k] = 1 - np.sum((res["Y"][k] - yhat) ** 2) / np.sum(res["Y"][k] ** 2)
        res["B"] = B
        res["R2"] = R2
        return res

    # ---------- quality criteria ----------
    def quality(self, res):
        X, rows = self.X, []
        for k in self.lvs:
            ind = self.blocks[k]
            l = res["load"][k]
            if len(ind) > 1 and self.modes[k] == "A":
                C = np.corrcoef(X[ind].values, rowvar=False)
                p = len(ind)
                alpha = p / (p - 1) * (1 - p / C.sum())
                rows.append([k, alpha, rhoA_fix(res["w"][k], C),
                             l.sum() ** 2 / (l.sum() ** 2 + (1 - l ** 2).sum()), (l ** 2).mean()])
        return pd.DataFrame(rows, columns=["LV", "alpha", "rho_A", "rho_C", "AVE"]).set_index("LV")

    def htmt(self, lvs=None):
        lvs = lvs or [k for k in self.lvs if self.modes[k] == "A" and len(self.blocks[k]) > 1]
        C = self.X.corr().abs()
        H = pd.DataFrame(np.nan, index=lvs, columns=lvs)
        for a in range(len(lvs)):
            for b in range(a):
                ia, ib = self.blocks[lvs[a]], self.blocks[lvs[b]]
                het = C.loc[ia, ib].values.mean()
                ca = C.loc[ia, ia].values
                cb = C.loc[ib, ib].values
                ma = ca[np.triu_indices(len(ia), 1)].mean()
                mb = cb[np.triu_indices(len(ib), 1)].mean()
                H.iloc[a, b] = het / np.sqrt(ma * mb)
        return H

    def srmr(self, res):
        X = self.X
        ind = [i for k in self.lvs for i in self.blocks[k]]
        S = X[ind].corr().values
        lvof = {i: k for k in self.lvs for i in self.blocks[k]}
        RL = res["Y"].corr()
        lam = {i: res["load"][lvof[i]][self.blocks[lvof[i]].index(i)] for i in ind}
        p = len(ind)
        Sig = np.eye(p)
        for a in range(p):
            for b in range(p):
                if a != b:
                    ia, ib = ind[a], ind[b]
                    r = 1 if lvof[ia] == lvof[ib] else RL.loc[lvof[ia], lvof[ib]]
                    Sig[a, b] = lam[ia] * lam[ib] * r
        tri = np.tril_indices(p, -1)
        return np.sqrt(np.mean((S[tri] - Sig[tri]) ** 2) * len(tri[0]) / (p * (p + 1) / 2))


def rhoA_fix(w, S):
    ww = np.outer(w, w)
    SS = S - np.diag(np.diag(S))
    den = w @ (ww - np.diag(np.diag(ww))) @ w
    return (w @ w) ** 2 * (w @ SS @ w) / den
