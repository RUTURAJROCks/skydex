"""Skeptic: is the odd/even (primary/secondary) depth difference robust?
Model at P2 ~ 2*0.6921976 with primary + secondary eclipses. Shapes: trapezoid (shared width+flat), pure V, Gaussian.
For each shape x error floor x data choice, fit (A) free depths D1,D2 and (B) D1=D2; report D1, D2, D1-D2 (sigma, chi2-rescaled)
and delta-chi2. Also jackknife by night, split halves, per-oid offsets, airmass, other bands with r shape fixed.
Usage: python skeptic/oddeven_robust.py"""
import numpy as np, pandas as pd
from scipy.optimize import least_squares
d = pd.read_csv("data/ztf_4422243433432653824.csv"); d = d[d.catflags == 0].copy()
d["dm"] = d.mag - d.groupby("oid").mag.transform("median")
P2 = 1.3843987; T0 = 59340.32941
def shape(x, w, f, kind):
    x = np.abs(x)
    if kind == "trap": return np.where(x < f, 1., np.clip((w - x) / max(w - f, 1e-6), 0, 1))
    if kind == "V": return np.clip(1 - x / w, 0, 1)
    if kind == "gauss": return np.exp(-.5 * (x / w) ** 2)
def model(p, t, kind, equal):
    P, c1, c2, w, f, D1, D2, base = p
    if equal: D2 = D1
    ph = ((t - T0) / P + .25) % 1 - .25
    return base + D1 * shape(ph - c1, w, f, kind) + D2 * shape(ph - c2, w, f, kind)
def fit(t, y, e, kind="trap", equal=False, fixed=None):
    p0 = np.array([P2, 0, .4997, .012 if kind != "gauss" else .006, .001, .5, .38, 0.])
    lo = [P2 - 3e-5, -.01, .48, .003, 0, 0, 0, -.1]; hi = [P2 + 3e-5, .01, .52, .04, .01 if kind == "trap" else .0100001, 2, 2, .1]
    free = np.ones(8, bool)
    if kind != "trap": free[4] = False; p0[4] = .01
    if equal: free[6] = False
    if fixed is not None:
        for k, v in fixed.items(): free[k] = False; p0[k] = v
    def res(q):
        p = p0.copy(); p[free] = q; return (y - model(p, t, kind, equal)) / e
    s = least_squares(res, p0[free], bounds=(np.array(lo)[free], np.array(hi)[free]))
    p = p0.copy(); p[free] = s.x; chi = np.sum(s.fun ** 2); dof = len(y) - free.sum()
    J = s.jac; cov = np.linalg.pinv(J.T @ J) * max(1, chi / dof); se = np.full(8, np.nan); se[free] = np.sqrt(np.diag(cov))
    return p, se, chi, dof
r = d[d.filtercode == "zr"]
print("== r band: shape x error floor x data choice")
for data_lbl, rr in (("all r", r), ("field 480 only", r[r.field == 480])):
    for kind in ("trap", "V", "gauss"):
        for floor in (0., .01, .02, .03, .05):
            t, y, e = rr.mjd.values, rr.dm.values, np.hypot(rr.magerr.values, floor)
            pa, sa, ca, da = fit(t, y, e, kind); pb, sb, cb, db = fit(t, y, e, kind, equal=True)
            dd = pa[5] - pa[6]; sdd = np.hypot(sa[5], sa[6])
            print(f"{data_lbl:15s} {kind:5s} floor {floor:.2f}: D1 {pa[5]:.3f}±{sa[5]:.3f} D2 {pa[6]:.3f}±{sa[6]:.3f} diff {dd:.3f} ({dd/sdd:.1f} sig) "
                  f"sec phase {pa[2]-pa[1]:.4f}; chi2/dof {ca/da:.2f}; dchi2(equal-free) {cb-ca:.1f} (scaled {(cb-ca)/(ca/da):.1f})")
t, y, e = r.mjd.values, r.dm.values, np.hypot(r.magerr.values, .02)
pa, sa, ca, da = fit(t, y, e, "trap"); print("\nreference trap fit params:", np.round(pa, 6))
# jackknife by night
nights = np.floor(t - .3).astype(int); ph = ((t - T0) / pa[0] + .25) % 1 - .25
ine = (np.abs(ph - pa[1]) < pa[3]) | (np.abs(ph - pa[2]) < pa[3]); jn = np.unique(nights[ine]); diffs = []
for n in jn:
    k = nights != n; q, s, _, _ = fit(t[k], y[k], e[k], "trap"); diffs.append((n, q[5], q[6], q[5] - q[6]))
jd = np.array([x[3] for x in diffs]); print(f"jackknife over {len(jn)} in-eclipse nights: diff min {jd.min():.3f} max {jd.max():.3f}; D1 range {min(x[1] for x in diffs):.3f}-{max(x[1] for x in diffs):.3f}, D2 range {min(x[2] for x in diffs):.3f}-{max(x[2] for x in diffs):.3f}")
# split halves
for lbl, k in (("MJD<59500", t < 59500), ("MJD>=59500", t >= 59500)):
    q, s, c, dof = fit(t[k], y[k], e[k], "trap", fixed={0: pa[0], 3: pa[3], 4: pa[4]})
    print(f"split {lbl}: N {k.sum()}, D1 {q[5]:.3f}±{s[5]:.3f}, D2 {q[6]:.3f}±{s[6]:.3f}, c1 {q[1]*pa[0]*1440:.1f} min, c2-c1 {q[2]-q[1]:.4f}")
for lbl, k in (("first 1/3", t < np.quantile(t, 1/3)), ("mid 1/3", (t >= np.quantile(t, 1/3)) & (t < np.quantile(t, 2/3))), ("last 1/3", t >= np.quantile(t, 2/3))):
    q, s, c, dof = fit(t[k], y[k], e[k], "trap", fixed={0: pa[0], 3: pa[3], 4: pa[4]})
    print(f"thirds {lbl}: D1 {q[5]:.3f}±{s[5]:.3f}, D2 {q[6]:.3f}±{s[6]:.3f}, primary centre offset {q[1]*pa[0]*1440:+.1f}±{s[1]*pa[0]*1440:.1f} min, secondary {(q[2]-.4997)*pa[0]*1440:+.1f}±{s[2]*pa[0]*1440:.1f} min")
# residuals of in-eclipse points
mres = y - model(pa, t, "trap", False)
print("\nin-eclipse r residuals (obs-model):")
for i in np.where(ine)[0]: print(f"  MJD {t[i]:.4f} ph {ph[i]:+.4f} dm {y[i]:.3f} model {y[i]-mres[i]:.3f} res {mres[i]:+.3f} airmass {r.airmass.values[i]:.2f} field {r.field.values[i]}")
print(f"out-of-eclipse r: rms {np.std(mres[~ine]):.3f}; corr(res, airmass) {np.corrcoef(mres[~ine], r.airmass.values[~ine])[0,1]:.3f}; slope {np.polyfit(r.airmass.values[~ine], mres[~ine], 1)[0]:.4f} mag/airmass")
f1474 = (r.field.values == 1474); print(f"field 1474 r points: N {f1474.sum()}, in eclipse {np.sum(f1474 & ine)}, raw median offset vs field 480 {r[r.field==1474].mag.median()-r[r.field==480].mag.median():+.3f}")
# other bands with r shape fixed
for band in ("zg", "zi"):
    b = d[d.filtercode == band]; tb, yb, eb = b.mjd.values, b.dm.values, np.hypot(b.magerr.values, .02)
    q, s, c, dof = fit(tb, yb, eb, "trap", fixed={0: pa[0], 1: pa[1], 2: pa[2], 3: pa[3], 4: pa[4]})
    phb = ((tb - T0) / pa[0] + .25) % 1 - .25
    print(f"{band}: shape fixed from r: D1 {q[5]:.3f}±{s[5]:.3f} D2 {q[6]:.3f}±{s[6]:.3f}; n within half-width prim/sec {np.sum(abs(phb-pa[1])<pa[3])}/{np.sum(abs(phb-pa[2])<pa[3])}")
    for i in np.where((abs(phb - pa[1]) < pa[3]) | (abs(phb - pa[2]) < pa[3]))[0]:
        print(f"    MJD {tb[i]:.4f} ph {phb[i]:+.4f} dm {yb[i]:.3f}±{b.magerr.values[i]:.3f} r-model-shape pred {model(np.r_[pa[:5], q[5], q[6], q[7]], tb[i:i+1], 'trap', False)[0]:.3f}")
