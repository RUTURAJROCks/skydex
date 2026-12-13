"""Two-eclipse fit at P2 = 2 x 0.6921976 d (ZTF r): primary and secondary trapezoids with separate depths, widths and
centres -> secondary phase (eccentricity hint), depth ratio. Then compares eclipse duration to the expectation for two
equal M dwarfs (mass and radius from Mann et al. 2015/2019 Ks relations via 2MASS Ks). Usage: python physics.py"""
import numpy as np, pandas as pd
from scipy.optimize import least_squares
d = pd.read_csv(next(f for f in [__import__("pathlib").Path(__file__).with_name("ztf_4422243433432653824.csv"), __import__("pathlib").Path("data/ztf_4422243433432653824.csv")] if f.exists()))
d["hmjd"] = d.hjd - 2400000.5   # heliocentric times (HJD - 2400000.5); ZTF mjd is at Earth
d = d[d.catflags == 0]; r = d[d.filtercode == "zr"]
t, m, e = r.hmjd.values, r.mag.values, np.hypot(r.magerr.values, 0.02); med = np.median(m)
P1 = 0.6921976; dip = m > med + .1; t0 = t[dip][np.argmax(m[dip])]
def trap(ph, D, c, w, f):
    x = np.abs(ph - c); return np.where(x < f, D, np.where(x < w, D * (w - x) / max(w - f, 1e-6), 0.))
def res(p):
    P, D1, c1, w1, D2, c2, w2, f, base = p
    ph = ((t - t0) / P + .25) % 1 - .25
    return (m - (base + trap(ph, D1, c1, w1, f) + trap(ph, D2, c2, w2, f))) / e
p0 = [2 * P1, .5, 0, .012, .3, .5, .012, .001, med]
s = least_squares(res, p0, bounds=([2 * P1 - 2e-5, 0, -.01, .003, 0, .45, .003, 0, med - .1], [2 * P1 + 2e-5, 2, .01, .04, 2, .55, .04, .01, med + .1]))
J = s.jac; cov = np.linalg.pinv(J.T @ J) * np.sum(s.fun ** 2) / (len(m) - len(p0)); se = np.sqrt(np.diag(cov))
P, D1, c1, w1, D2, c2, w2, f, base = s.x
print(f"P = {P:.7f} ± {se[0]:.7f} d; primary depth {D1:.3f}±{se[1]:.3f} mag, half-width {w1*P*1440:.1f}±{se[3]*P*1440:.1f} min")
print(f"secondary depth {D2:.3f}±{se[4]:.3f} mag at phase {c2-c1:.4f}±{np.hypot(se[2],se[5]):.4f}, half-width {w2*P*1440:.1f}±{se[6]*P*1440:.1f} min; chi2/dof {np.sum(s.fun**2)/(len(m)-len(p0)):.2f}")
print(f"T0 (primary minimum, HJD - 2400000.5) = {t0 + c1*P:.5f}")
# expectation for two equal M dwarfs
Ks = None
try:
    from astroquery.vizier import Vizier; import astropy.units as u; from astropy.coordinates import SkyCoord
    v = Vizier(columns=["Kmag", "e_Kmag", "Jmag", "Hmag"], vizier_server="vizier.cfa.harvard.edu").query_region(SkyCoord(231.19722, 3.98379, unit="deg"), radius=3 * u.arcsec, catalog="II/246/out")
    Ks = float(v[0]["Kmag"][0]); print("2MASS J H Ks:", float(v[0]["Jmag"][0]), float(v[0]["Hmag"][0]), Ks)
except Exception as ex: print("2MASS ERROR", repr(ex)[:100])
if Ks:
    MK = Ks + 5 + 5 * np.log10(13.4622 / 1000) + 2.5 * np.log10(2)   # per star, equal pair
    x = MK - 7.5
    M = 10 ** (-0.642 - 0.208 * x - 8.43e-4 * x**2 + 7.87e-3 * x**3 + 1.42e-4 * x**4 - 2.13e-4 * x**5)   # Mann+2019 (n=5)
    R = 1.9515 - 0.3520 * MK + 0.01680 * MK**2                                                              # Mann+2015
    a = (M * 2 * (P / 365.25) ** 2) ** (1 / 3) * 215.03                                                    # R_sun
    Tc = P / np.pi * np.arcsin(2 * R / a) * 1440
    print(f"per-star M_Ks {MK:.2f}: mass {M:.3f} Msun, radius {R:.3f} Rsun; a = {a:.2f} Rsun; central-eclipse total duration {Tc:.0f} min vs observed {2*w1*P*1440:.0f} min")
    # impact parameter from duration: (2R)^2 - b^2 = ((pi*T/P) a)^2  (b in R_sun, small-angle)
    half = np.pi * (2 * w1 * P) / P * a / 2; b = np.sqrt(max((2 * R) ** 2 - (2 * half) ** 2, 0)) if False else np.sqrt(max((2*R)**2 - (np.pi*2*w1*a)**2, 0))
    print(f"implied impact parameter {b:.3f} Rsun = {b/(2*R):.2f} of (R1+R2); inclination ~ {np.degrees(np.arccos(b/a)):.1f} deg")
