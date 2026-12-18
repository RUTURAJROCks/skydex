"""R1007-01 eclipse measurements (cloud 2026-12-15): each eclipse (cycle) is fitted with a Gaussian dip on a flat
baseline (scipy curve_fit, free centre/depth/width/baseline), giving mid-eclipse time, depth (mag) and FWHM; a weighted
linear ephemeris T = T0 + P*E then gives the period and its error, and O-C per eclipse. Points: n_comp >= 5."""
import numpy as np, pandas as pd
from scipy.optimize import curve_fit
L = pd.read_parquet("data/p1007_target_lc.parquet")
L = L[(L.cand == "R1007-01") & np.isfinite(L.mag_cal) & (L.n_comp >= 5) & L.t.notna()].copy()
L["th"] = (pd.to_datetime(L.t) - pd.Timestamp("2026-11-14 12:17:32")).dt.total_seconds() / 3600
L["r"] = L.groupby("filt").mag_cal.transform(lambda m: m - m.median())
f = lambda t, t0, d, s, b: b + d * np.exp(-0.5 * ((t - t0) / s) ** 2)
P0 = 1.9541; t_first = L[L.r > 0.3].th.min(); rows = []
for E in range(8):
    tc = t_first + E * P0; w = L[(L.th > tc - 0.6) & (L.th < tc + 0.6)]
    if (w.r > 0.2).sum() < 3: continue
    try:
        p, C = curve_fit(f, w.th, w.r, p0=[w.th[w.r.idxmax()], 0.6, 0.1, 0], sigma=np.maximum(w.err, 0.01), absolute_sigma=False)
    except Exception as e: print(E, e); continue
    e = np.sqrt(np.diag(C)); b = w.iloc[(w.th - p[0]).abs().argsort()[:5]]
    rows.append(dict(E=E, filt=w.filt.mode()[0], dets=",".join(map(str, sorted(w.det.unique()))), n=len(w), t0_h=p[0], t0_err_h=e[0],
                     depth=p[1], depth_err=e[1], fwhm_min=2.355 * abs(p[2]) * 60, rms=np.std(w.r - f(w.th, *p))))
R = pd.DataFrame(rows)
A = np.vstack([np.ones(len(R)), R.E]).T; W = (1 / R.t0_err_h ** 2).values; tt = R.t0_h.values
cov = np.linalg.inv(A.T @ (A * W[:, None])); sol = cov @ A.T @ (W * tt)
R["O_C_min"] = (R.t0_h - A @ sol) * 60
chi2 = float(((tt - A @ sol) ** 2 * W).sum()); s = np.sqrt(max(chi2 / (len(R) - 2), 1))
P, Perr = sol[1], np.sqrt(cov[1, 1]) * s
T0 = pd.Timestamp("2026-11-14 12:17:32") + pd.Timedelta(hours=sol[0])
pd.set_option("display.width", 200); print(R.round(4).to_string(index=False))
print(f"P = {P:.5f} +- {Perr:.5f} h ({P/24:.6f} d); T0 = {T0} UTC (+- {np.sqrt(cov[0,0])*s*60:.2f} min); chi2/dof = {chi2/(len(R)-2):.2f}")
odd, even = R[R.E % 2 == 1].depth, R[R.E % 2 == 0].depth
print(f"odd depth mean {odd.mean():.3f} (n={len(odd)}), even {even.mean():.3f} (n={len(even)}); note each eclipse is in a different filter")
R.to_csv("data/p1007_r01_eclipses.csv", index=False)
