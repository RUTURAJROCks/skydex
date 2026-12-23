"""Sizes of the two stars in star 1 and star 3 from the eclipse shapes (parent entry's ZTF r and TESS light curves, no network).
Model: two spheres with quadratic limb darkening (Claret 2017 for TESS, Claret & Bloemen 2011 for r, near 3300-3500 K), circular
orbit, equal radii (0.8 and 1.2 ratios as checks), free surface-brightness ratio, stray light and time offset per TESS sector.
TESS cutout times are corrected to the Solar System's centre for the middle of the chip, not the star, hence the time offsets."""
import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
import functools, numpy as np, pandas as pd
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__))
LC = os.path.join(H, "../../../../code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries")
RSUN, G = 6.957e8, 6.674e-11
# period (d), eclipse time (HJD(UTC) - 2400000.5), velocity amplitudes and the error of their sum (km/s) from masses.py
STARS = {"star 1": (867734477859253760, 5.65553, 58850.3812, 47.2, 49.0, 3.0), "star 3": (1156578862533833088, 3.501772, 59699.2353, 56.8, 64.2, 3.6)}
XG, WG = np.polynomial.legendre.leggauss(48)
def hidden(d, k, u1, u2):
    """fraction of a limb-darkened disc of radius 1 hidden by a disc of radius k at distance d"""
    if d >= 1 + k: return 0.
    s, full = 0., max(0., min(1., k - d)); ld = lambda r: 1 - u1 * (1 - np.sqrt(np.clip(1 - r * r, 0, 1))) - u2 * (1 - np.sqrt(np.clip(1 - r * r, 0, 1))) ** 2
    if full > 0: r = full * (XG + 1) / 2; s += np.sum(WG * full / 2 * 2 * np.pi * r * ld(r))
    a, b = max(abs(d - k), full), min(1., d + k)
    if b > a:
        th = (XG + 1) * np.pi / 4; r = a + (b - a) * np.sin(th) ** 2; w = WG * np.pi / 4 * (b - a) * 2 * np.sin(th) * np.cos(th)
        s += np.sum(w * 2 * r * np.arccos(np.clip((d * d + r * r - k * k) / (2 * d * r), -1, 1)) * ld(r))
    return s / (np.pi * (1 - u1 / 3 - u2 / 6))
@functools.lru_cache(None)
def table(k, u): z = np.linspace(1e-6, 1 + k, 241); return z, np.array([hidden(x, k, *u) for x in z])
def flux(t, P, T, rA, rB, ci, J, u, ecw):
    p = ((t - T) / P + .25) % 1 - .25; near = np.abs(p) < .25; q = p - .5 - 2 * ecw / np.pi
    dist = lambda f: np.sqrt(np.sin(2 * np.pi * f) ** 2 + (ci * np.cos(2 * np.pi * f)) ** 2)
    k = round(rB / rA, 6); a = np.where(near, np.interp(dist(p) / rA, *table(k, u), right=0.), 0.); b = np.where(near, 0., np.interp(dist(q) / rB, *table(round(1 / k, 6), u), right=0.))
    return 1 - (rA ** 2 * a + J * rB ** 2 * b) / (rA ** 2 + J * rB ** 2)
def load(n):
    s, P, T = STARS[n][:3]; h = P / 2; z = pd.read_csv(f"{LC}/ztf_{s}.csv"); z = z[z.filtercode == "zr"]; x = np.abs((z.t.values - T + h / 2) % h - h / 2) * 1440
    m = z.dm.values - np.median(z.dm.values[x > 90]); k = x < 130; sc = 1.4826 * np.median(np.abs(m[x > 90])); Z = dict(t=z.t.values[k], f=10 ** (-.4 * m[k]), e=np.maximum(z.e.values[k], sc) * .92, g=np.floor(z.t.values[k]))
    d = pd.read_csv(f"{LC}/tess_{s}.csv"); t, f = d.bjd.values - 2400000.5 - 69.2 / 86400, d.flux.values.copy(); m = np.round((t - T) / h); x = np.abs(t - T - m * h) * 1440; ok = np.zeros(len(t), bool)
    for e in np.unique(m):
        i = (m == e) & (x < 130); o = i & (x > 75)
        if (i & (x < 45)).sum() >= 6 and o.sum() >= 5: f[i] /= np.polyval(np.polyfit(t[o] - t[o].mean(), f[o], 1), t[i] - t[o].mean()); ok |= i
    sd = 1.4826 * np.median(np.abs(f[ok & (x > 75)] - 1)); return Z, dict(t=t[ok], f=f[ok], e=np.full(ok.sum(), sd), g=m[ok], s=np.unique(d.sector.values[ok], return_inverse=True)[1])
SUB = np.array([-4, -2, 0, 2, 4]) / 1440.                       # 10 min exposures
def fit(n, Z, Q, k=1., uT=(.155, .45), uR=(.40, .35), x0=None, ns=None):
    P, T = STARS[n][1:3]; ns = ns or Q["s"].max() + 1
    def parts(p):
        rs, ci, JT, Jr, dT, ecw, nr = p[:7]; rA = rs / (1 + k); l3, ds = np.asarray(p[7:7+ns])[Q["s"]], np.asarray(p[7+ns:])[Q["s"]] / 1440
        a = flux(Z["t"], P, T + dT / 1440, rA, rA * k, ci, Jr, uR, ecw * 1e-3) * nr
        b = np.mean([flux(Q["t"] + s, P, T + ds, rA, rA * k, ci, JT, uT, ecw * 1e-3) for s in SUB], 0); return a, b * (1 - l3) + l3
    def res(p): a, b = parts(p); return np.r_[3 * np.arctan((Z["f"] - a) / Z["e"] / 3), 3 * np.arctan((Q["f"] - b) / Q["e"] / 3)]
    best = None
    for s in ([x0] if x0 is not None else [[.049, .019, 1, 1, 0, .7, 1] + [0.] * 2 * ns, [.082, .054, 1, 1, 0, 0, 1] + [.4] * ns + [0.] * ns, [.10, .085, 1, 1, 0, 0, 1] + [.2] * ns + [0.] * ns]):
        r = least_squares(res, s, bounds=([.01, 0, .4, .4, -6, -5, .97] + [-.3] * ns + [-6] * ns, [.25, .2, 2.5, 2.5, 6, 5, 1.03] + [.8] * ns + [6] * ns), x_scale=[.01, .01, .1, .1, .5, .5, .005] + [.1] * ns + [.5] * ns, diff_step=1e-4)
        if best is None or r.cost < best.cost: best = r
    a, b = parts(best.x); return best.x, ((Z["f"] - a) / Z["e"]), ((Q["f"] - b) / Q["e"])
def report(n):
        out = []; print = lambda x: out.append(x)
        P, K1, K2, eK = STARS[n][1], *STARS[n][3:]; Z, Q = load(n); x, rz, rq = fit(n, Z, Q); ns = Q["s"].max() + 1
        bad = [g for g in np.unique(Q["g"]) if np.std(rq[Q["g"] == g]) > 2.5]; k = ~np.isin(Q["g"], bad); Q = {a: b[k] for a, b in Q.items()}; x, rz, rq = fit(n, Z, Q, x0=x, ns=ns)
        a = lambda p: (K1 + K2) * 1e3 * P * 86400 / (2 * np.pi) / np.sqrt(1 - p[1] ** 2) / RSUN
        print(f"{n}: {len(np.unique(Q['g']))} TESS eclipses (left out for bad data: {len(bad)}), {len(rz)} ZTF r points; scatter/expected {rz.std():.2f}, {rq.std():.2f}")
        print(f"  (R1+R2)/a {x[0]:.4f}, inclination {np.degrees(np.arccos(x[1])):.2f} deg, surface brightness ratio TESS {x[2]:.3f}, r {x[3]:.3f}, e cos w {x[5]*1e-3:.5f}, stray light {np.round(x[7:7+ns], 3)}, time offsets {np.round(x[7+ns:], 2)} min")
        print(f"  a = {a(x):.2f} Rsun; mean radius {x[0]*a(x)/2:.3f} Rsun; sin^3 i = {(1-x[1]**2)**1.5:.4f}")
        for kk in (.8, 1.2): y, u, v = fit(n, Z, Q, k=kk, x0=x, ns=ns); print(f"  radius ratio {kk}: mean radius {y[0]*a(y)/2:.3f}, chi2 change {np.sum(u**2)+np.sum(v**2)-np.sum(rz**2)-np.sum(rq**2):+.1f}")
        for uT, uR in (((.26, .57), (.60, .25)), ((.05, .35), (.20, .40))): y, u, v = fit(n, Z, Q, uT=uT, uR=uR, x0=x, ns=ns); print(f"  limb darkening {uT} {uR}: mean radius {y[0]*a(y)/2:.3f}, chi2 change {np.sum(u**2)+np.sum(v**2)-np.sum(rz**2)-np.sum(rq**2):+.1f}")
        rng, B = np.random.default_rng(3), []
        for _ in range(60):
            zi = np.concatenate([np.where(Z["g"] == g)[0] for g in rng.choice(np.unique(Z["g"]), len(np.unique(Z["g"])))]); qi = np.concatenate([np.where(Q["g"] == g)[0] for g in rng.choice(np.unique(Q["g"]), len(np.unique(Q["g"])))])
            y = fit(n, {a_: b[zi] for a_, b in Z.items()}, {a_: b[qi] for a_, b in Q.items()}, x0=x, ns=ns)[0]; B.append((y[0], np.degrees(np.arccos(y[1])), y[2], y[3], y[0] * a(y) / 2))
        s = np.ptp(np.percentile(B, [16, 84], axis=0), axis=0) / 2; R = x[0] * a(x) / 2
        print(f"  errors from resampling eclipses: (R1+R2)/a {s[0]:.4f}, inclination {s[1]:.2f}, brightness ratios {s[2]:.3f} {s[3]:.3f}, radius {s[4]:.3f}; with the velocity error: mean radius {R:.3f} +- {np.hypot(s[4], R*eK/(K1+K2)):.3f} Rsun")
        return "\n".join(out)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex:
        for r in ex.map(report, STARS): print(r, flush=True)
