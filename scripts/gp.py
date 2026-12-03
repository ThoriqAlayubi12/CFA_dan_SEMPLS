from scipy.stats import f, ncf
def n_req(k, f2, a=0.05, pw=0.80):
    n = k + 2
    while True:
        d2 = n - k - 1
        crit = f.ppf(1 - a, k, d2)
        if 1 - ncf.cdf(crit, k, d2, f2 * n) >= pw: return n
        n += 1
for pw in (0.80, 0.95):
    print("power", pw)
    for k in range(1, 9):
        print(k, [n_req(k, e, pw=pw) for e in (0.02, 0.15, 0.35)])
# detail for k=5 f2=0.15
k, n = 5, n_req(5, 0.15)
d2 = n - k - 1; crit = f.ppf(.95, k, d2); lam = 0.15 * n
print("k5 n", n, "lambda", round(lam, 3), "Fcrit", round(crit, 4), "power", round(1 - ncf.cdf(crit, k, d2, lam), 4), "df", k, d2)
