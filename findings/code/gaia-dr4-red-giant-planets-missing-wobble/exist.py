"""Does the star move at least as much as the published RV planet requires?  (Gaia DR4 epoch astrometry)

A published RV orbit (K, P, e) fixes a0*sin(i) of the star: a0min = K P sqrt(1-e^2)/(2 pi) * parallax.
Model "none"  : background (5 params, or + acceleration, or + jerk) + white jitter.
Model "planet": same background + Keplerian orbit with a0 = a0min/sin(i); free tilt i, node, phase; P within its error.
T = nu ln(chi2_planet,best/chi2_none):  T>0 the required wobble is not there;  T<0 the planet model is better.
S = the same number expected (no noise) for a star that does not move: how much power the data have.
BF = chi2-likelihood ratio averaged over isotropic orientation, uniform phase and the published errors of P,e,omega,K,parallax.
"""
import os
import numpy as np

EPOCHS = os.environ.get("EPOCHS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "epochs"))
JD_J2010 = 2455197.5
JD_REF = 2457936.875   # J2017.5
AU_KM = 1.495978707e8


# ------------------------------------------------------------------ data
def load(sid, min_ccd=4, epochs=None):
    z = np.load(os.path.join(epochs or EPOCHS, f"{sid}.npz"))
    x, ex, th, tt, used = (z[k][:, 1:10] for k in ("x", "ex", "th", "tt", "used"))
    ex = ex.astype(float)
    out = []
    for k in range(len(x)):
        if z["mp"][k] or z["bl"][k]:
            continue
        m = used[k] & np.isfinite(x[k]) & np.isfinite(ex[k]) & (ex[k] > 0) & np.isfinite(tt[k])
        if m.sum() < min_ccd or not np.isfinite(z["pf"][k]) or not np.isfinite(z["bary"][k]):
            continue
        w = 1 / ex[k][m] ** 2
        xm = (w * x[k][m]).sum() / w.sum()
        err = max(np.sqrt(1 / w.sum()), np.std(x[k][m], ddof=1) / np.sqrt(m.sum()))
        jd = JD_J2010 + (tt[k][m].mean() + z["bary"][k]) / 86400e9
        a = np.radians(th[k][m])
        out.append((jd, xm, err, np.arctan2(np.sin(a).mean(), np.cos(a).mean()), z["pf"][k], m.sum(), z["g"][k]))
    if not out:
        raise RuntimeError("no usable transits")
    o = np.array(out)
    o = o[np.argsort(o[:, 0])]
    return dict(jd=o[:, 0], w=o[:, 1], sig=o[:, 2], psi=o[:, 3], pf=o[:, 4], nccd=o[:, 5], g=o[:, 6])


def background(d, nbg):
    t = (d["jd"] - JD_REF) / 365.25
    s, c = np.sin(d["psi"]), np.cos(d["psi"])
    X = [s, c, t * s, t * c, d["pf"]]
    if nbg >= 7:
        X += [t ** 2 * s, t ** 2 * c]
    if nbg >= 9:
        X += [t ** 3 * s, t ** 3 * c]
    return np.column_stack(X)


def wls(X, y, var):
    sw = 1 / np.sqrt(var)
    b, *_ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)
    return b, y - X @ b


def fit_jitter(X, y, sig):
    """ML white jitter for a linear model; returns (nll, s, beta, resid)."""
    def f(s):
        v = sig ** 2 + s * s
        b, r = wls(X, y, v)
        return 0.5 * np.sum(r * r / v + np.log(2 * np.pi * v)), b, r
    grid = np.concatenate([[0.0], np.geomspace(0.003, 30, 45)])
    L = [f(s)[0] for s in grid]
    k = int(np.argmin(L))
    lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
    for _ in range(35):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(m1)[0] < f(m2)[0]:
            hi = m2
        else:
            lo = m1
    s = 0.5 * (lo + hi)
    n, b, r = f(s)
    if L[k] < n:
        s = grid[k]
        n, b, r = f(s)
    return n, s, b, r


def prep(sid, vr=None, epochs=None, d=None):
    """Load, remove perspective acceleration if RV known, clip 5-MAD outliers of the 5-parameter fit."""
    d = load(sid, epochs=epochs) if d is None else d
    X = background(d, 5)
    _, s0, b, r = fit_jitter(X, d["w"], d["sig"])
    if vr is not None and np.isfinite(vr) and vr != 0:
        raw = d["w"].copy()
        t = (d["jd"] - JD_REF) / 365.25
        for _ in range(2):
            q = (vr / 4.74047) * b[4] / 2.06264806e8
            d["w"] = raw + q * t ** 2 * (b[2] * np.sin(d["psi"]) + b[3] * np.cos(d["psi"]))
            _, s0, b, r = fit_jitter(X, d["w"], d["sig"])
    z = r / np.sqrt(d["sig"] ** 2 + s0 ** 2)
    med = np.median(z)
    mad = max(1.4826 * np.median(np.abs(z - med)), 1e-9)
    keep = np.abs(z - med) < 5 * mad
    d = {k: v[keep] for k, v in d.items()}
    d["nclip"] = int((~keep).sum())
    d["plx"] = float(b[4])
    return d


# ------------------------------------------------------------------ orbit pieces
def kepler_E(M, e):
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi
    E = M + e * np.sin(M) if e < 0.8 else M + 0.85 * e * np.sign(np.sin(M))
    for _ in range(60):
        dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        E = E - dE
        if np.max(np.abs(dE)) < 1e-10:
            break
    return E


def orbit_cols(d, P, e, tp):
    E = kepler_E(2 * np.pi * (d["jd"] - tp) / P, e)
    X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    s, c = np.sin(d["psi"]), np.cos(d["psi"])
    return np.column_stack([X * c, X * s, Y * c, Y * s])     # A, B, F, G


def ti(a0, inc, om, Om):
    ci, co, so, cO, sO = np.cos(inc), np.cos(om), np.sin(om), np.cos(Om), np.sin(Om)
    return np.stack([a0 * (co * cO - so * sO * ci), a0 * (co * sO + so * cO * ci),
                     a0 * (-so * cO - co * sO * ci), a0 * (-so * sO + co * cO * ci)], axis=-1)


def orient_grid(ncos=41, nOm=36, imin_deg=3.0):
    cmax = np.cos(np.radians(imin_deg))
    ci = np.linspace(-cmax, cmax, ncos)
    Om = np.arange(nOm) * 2 * np.pi / nOm
    C, O = np.meshgrid(ci, Om, indexing="ij")
    return np.arccos(C).ravel(), O.ravel()


INC, OMG = orient_grid()


def unit_ti(om):
    """Thiele-Innes constants of a unit a0*sin(i) orbit on the orientation grid."""
    return ti(1 / np.sin(INC), INC, om, OMG)


def a0min(K, P, e, plx):
    return K / 1000 * P * 86400 * np.sqrt(1 - e * e) / (2 * np.pi) / AU_KM * plx


class Star:
    """Pre-computed projections for one star and one background."""

    def __init__(self, d, nbg):
        self.d, self.nbg = d, nbg
        self.X = background(d, nbg)
        self.y = d["w"]
        self.nll0, self.s0, self.b0, self.r0 = fit_jitter(self.X, self.y, d["sig"])
        self.W = 1 / (d["sig"] ** 2 + self.s0 ** 2)
        self.N = len(self.y)
        self.nu = self.N - self.X.shape[1]
        XtW = self.X.T * self.W
        self.P = np.linalg.solve(XtW @ self.X, XtW)
        self.r = self.y - self.X @ (self.P @ self.y)
        self.c0 = float(np.sum(self.W * self.r ** 2))
        self.bic0 = 2 * self.nll0 + (self.X.shape[1] + 1) * np.log(self.N)

    def proj(self, V):
        return V - self.X @ (self.P @ V)

    def MB(self, P, e, tp, R):
        U = self.proj(orbit_cols(self.d, P, e, tp))
        WU = U * self.W[:, None]
        return U.T @ WU, WU.T @ R


def phases(e):
    return np.arange(36) / 36 if e < 0.5 else np.arange(72) / 72


def periods(P, Pe):
    Pe = 0.01 * P if not np.isfinite(Pe) or Pe <= 0 else min(Pe, 0.1 * P)
    return P + np.array([-3, -1.5, 0, 1.5, 3]) * Pe


def scan(star, P, Pe, e, om, a, R=None, want=True):
    """Minimum chi2 of the K-imposed orbit over orientation, phase and P (+-3 sigma) for each column of R
    (columns = data sets already projected). Also the noise-free forecast S. om None -> scanned."""
    if R is None:
        R = star.r[:, None]
    oms = [om] if om is not None and np.isfinite(om) else (np.arange(8) * np.pi / 4 if e > 0.05 else [0.0])
    c0 = np.sum(star.W[:, None] * R ** 2, axis=0)
    best = np.full(R.shape[1], np.inf)
    arg = [None] * R.shape[1]
    S = np.inf
    for o in oms:
        T = unit_ti(o) * a
        for p in periods(P, Pe):
            for ph in phases(e):
                M, B = star.MB(p, e, JD_REF + ph * p, R)
                q = np.einsum("ij,jk,ik->i", T, M, T)
                S = min(S, q.min())
                c = q[:, None] - 2 * T @ B
                k = np.argmin(c, axis=0)
                v = c[k, np.arange(R.shape[1])] + c0
                imp = v < best
                if imp.any():
                    best[imp] = v[imp]
                    if want:
                        for j in np.where(imp)[0]:
                            arg[j] = (p, ph, o, INC[k[j]], OMG[k[j]])
    T_ = star.nu * np.log(best / c0)
    S_ = star.nu * np.log(1 + S / star.nu)
    return T_, best, c0, arg, S_


def bayes(star, tgt, R=None, ndraw=60, nph=24, seed=1, plx=None, plxe=0.0):
    """ln BF(planet/none) with isotropic tilt, uniform node and phase, RV parameters drawn from published errors."""
    if R is None:
        R = star.r[:, None]
    rng = np.random.default_rng(seed)
    c0 = np.sum(star.W[:, None] * R ** 2, axis=0)
    tot = np.zeros(R.shape[1])
    n = 0
    f = lambda v, s: v + (rng.normal() * s if np.isfinite(s) else 0.0)
    for k in range(ndraw):
        P = max(f(tgt["P"], min(tgt["P_err"], 0.1 * tgt["P"]) if np.isfinite(tgt["P_err"]) else 0.01 * tgt["P"]), 1.0)
        e0 = tgt["e"] if np.isfinite(tgt["e"]) else 0.0
        e = float(np.clip(abs(f(e0, tgt["e_err"] if np.isfinite(tgt["e_err"]) else 0.0)), 0, 0.95))
        om = np.radians(f(tgt["om"], tgt["om_err"])) if np.isfinite(tgt["om"]) else rng.uniform(0, 2 * np.pi)
        K = max(f(tgt["K"], tgt["K_err"]), 0.05 * tgt["K"])
        a = a0min(K, P, e, plx if plx is not None else tgt["plx"])
        T = unit_ti(om) * a
        np_ = nph if e < 0.5 else 2 * nph
        ph0 = rng.uniform()
        for j in range(np_):
            M, B = star.MB(P, e, JD_REF + (ph0 + j / np_) * P, R)
            q = np.einsum("ij,jk,ik->i", T, M, T)
            c = (q[:, None] - 2 * T @ B) / c0
            tot += np.exp(-0.5 * star.nu * np.log1p(c)).mean(axis=0) / np_
        n += 1
    return np.log(tot / n)
