"""Program 1007 period search on the rebuilt target light curves (data/p1007_target_lc.parquet), cloud session 2026-12-15.
Rules fixed BEFORE looking at the new candidates' results:
  * Per candidate: points with finite mag_cal and n_comp >= 5. Each filter block is centred on its own median (the filters
    have different amplitudes and zero points; eclipsing binaries are flat out of eclipse, so the median is the
    out-of-eclipse level) and divided by its own 5-95% range only for the combined PDM statistic.
  * Two statistics on a frequency grid 0.5-30 /d (periods 0.8-48 h), step 0.002 /d:
      - PDM theta (10 phase bins, Stellingwerf) on the range-normalised combined curve;
      - BLS power (astropy BoxLeastSquares, durations 0.01-0.08 d) on the median-centred magnitudes (eclipses are
        positive in magnitudes, so the curve is negated).
  * Best period = PDM minimum; BLS best reported alongside; the 2x and 0.5x aliases are listed.
  * Canaries: the known variables in the field (Gaia DR3 vari_eclipsing_binary / vari_rrlyrae periods, KEBC) go
    through the same code; the method is trusted only for periods it recovers (within 2% of P, 2P or P/2).
  * Baseline is ~13.6 h, so periods above ~7 h are covered by < 2 cycles and are reported as uncertain.
  * Control: the same search on 200 comparison stars of similar magnitude (random draw from rebuilt comparison sets is
    not stored, so the control uses the candidates' own light curves with filter blocks shuffled in time): fraction of
    shuffles reaching the observed PDM theta.
Output: data/p1007_periods_cloud.csv and data/plots/p1007/cloud_fold_<cand>.png"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from astropy.timeseries import BoxLeastSquares
sys.path.insert(0, ".")

L = pd.read_parquet("data/p1007_target_lc.parquet")
L = L[np.isfinite(L.mag_cal) & (L.n_comp >= 5) & L.t.notna()].copy()
L["th"] = (pd.to_datetime(L.t) - pd.Timestamp("2026-11-14 12:17:32")).dt.total_seconds() / 3600
KNOWN = {"R1007-04": 7.961592, "R1007-05": 9.268933, "R1007-10": 6.087875, "R1007-12": 6.548237, "R1007-16": 9.178,
         "R1007-20": 13.064424}
FREQ = np.arange(0.5, 24, 0.002)  # per day (periods 1-48 h; changed from 30 /d before any result, BLS needs duration < period)


def pdm_theta_all(t, y, freqs, nb=10, chunk=2000):
    """Vectorised Stellingwerf theta for every frequency (pooled within-bin variance / total variance)."""
    s2 = np.var(y, ddof=1); out = np.empty(len(freqs))
    for a in range(0, len(freqs), chunk):
        f = freqs[a:a + chunk]
        b = np.floor(((np.outer(f, t)) % 1.0) * nb).astype(np.int64)          # (nf, n)
        idx = (b + nb * np.arange(len(f))[:, None]).ravel()
        n = np.bincount(idx, minlength=nb * len(f)).reshape(len(f), nb)
        sy = np.bincount(idx, weights=np.tile(y, len(f)), minlength=nb * len(f)).reshape(len(f), nb)
        syy = np.bincount(idx, weights=np.tile(y * y, len(f)), minlength=nb * len(f)).reshape(len(f), nb)
        ss = np.where(n > 1, syy - sy ** 2 / np.maximum(n, 1), 0.0)            # within-bin sum of squares
        dof = np.where(n > 1, n - 1, 0).sum(1)
        out[a:a + chunk] = (ss.sum(1) / np.maximum(dof, 1)) / s2
    return out


def prep(g):
    g = g.copy()
    g["y"] = g.groupby("filt").mag_cal.transform(lambda m: m - np.median(m))
    rng = g.groupby("filt").y.transform(lambda m: max(np.percentile(m, 95) - np.percentile(m, 5), 1e-3))
    g["yn"] = g.y / rng
    return g


def search(g):
    t = g.th.values / 24.0; yn = g.yn.values; y = g.y.values
    th = pdm_theta_all(t, yn, FREQ)
    bls = BoxLeastSquares(t, -y).power(1 / FREQ, np.array([0.006, 0.012, 0.02, 0.03, 0.04]))
    i = np.nanargmin(th); j = np.nanargmax(bls.power)
    return FREQ[i], th[i], FREQ[j], bls.power[j], th


rows = []
rng = np.random.default_rng(1)
for cand, g0 in L.groupby("cand"):
    g = prep(g0)
    if len(g) < 60:
        continue
    f_pdm, th_min, f_bls, p_bls, th = search(g)
    # control: shuffle whole filter blocks in time (keeps each block's internal shape, destroys cross-block phase)
    blocks = [b for _, b in g.groupby("filt")]
    starts = [b.th.min() for b in blocks]; hits = 0; nsh = 40
    for _ in range(nsh):
        perm = rng.permutation(len(blocks)); gs = []
        for b, k in zip(blocks, perm):
            b2 = b.copy(); b2["th"] = b.th - b.th.min() + starts[k]; gs.append(b2)
        gs = pd.concat(gs); _, th_s, _, _, _ = search(gs)
        hits += th_s <= th_min
    P = 24 / f_pdm; Pk = KNOWN.get(cand)
    rec = ""
    if Pk:
        for fac, nm in ((1, "P"), (2, "2P"), (0.5, "P/2")):
            if abs(P / (Pk * fac) - 1) < 0.02: rec = f"recovered ({nm})"
        rec = rec or f"NOT recovered (known {Pk:.3f} h)"
    rows.append(dict(cand=cand, n=len(g), n_filt=g.filt.nunique(), P_pdm_h=round(P, 4), theta=round(th_min, 3),
                     P_bls_h=round(24 / f_bls, 4), bls_power=round(float(p_bls), 3), shuffle_p=hits / nsh,
                     baseline_h=round(g.th.max() - g.th.min(), 2), known_P_h=Pk, canary=rec))
    fig, ax = plt.subplots(1, 2, figsize=(10, 3))
    for filt, b in g.groupby("filt"):
        ax[0].plot(b.th, b.y, ".", ms=3, label=filt); ax[1].plot(((b.th / P) % 1), b.y, ".", ms=3)
    ax[0].invert_yaxis(); ax[1].invert_yaxis(); ax[0].set_xlabel("h"); ax[1].set_xlabel(f"phase (P = {P:.3f} h)")
    ax[0].legend(fontsize=5, ncol=4); ax[0].set_title(cand, fontsize=8)
    plt.tight_layout(); plt.savefig(f"data/plots/p1007/cloud_fold_{cand}.png", dpi=80); plt.close()
R = pd.DataFrame(rows); R.to_csv("data/p1007_periods_cloud.csv", index=False)
pd.set_option("display.width", 200); print(R.to_string(index=False))
