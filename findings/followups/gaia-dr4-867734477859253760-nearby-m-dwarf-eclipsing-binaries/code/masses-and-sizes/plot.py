"""The figure: top, Gaia's own single-visit velocities against orbital phase, with the orbits fitted to the spectra (masses.py);
bottom, TESS eclipses with the fitted model (sizes.py). Needs matplotlib; writes the WebP in the assets folder."""
import os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, masses as M, sizes as S
INK, INK2, A, B, GRID = "#191919", "#666666", "#257de0", "#f47230", "#e4e4e4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": "#bdbdbd", "axes.linewidth": .8})
ORB = {"star 1": (867734477859253760, 48.5, 47.2, 49.0, "0.27 and 0.26 solar masses", "5.656 d"), "star 3": (1156578862533833088, -6.5, 56.8, 64.2, "0.34 and 0.30 solar masses", "3.502 d")}
fig, ax = plt.subplots(2, 2, figsize=(10, 8.0)); V = pd.read_csv(f"{M.H}/gaia_velocities.csv")
for j, n in enumerate(ORB):
    f, P, T, tn, _ = M.STARS[n]; sid, g, KA, KB, txt, per = ORB[n]; a = ax[0, j]; d = V[(V.source_id == sid) & V.rv_validity_flag]; ph = ((d.hjd.values - T) / P) % 1; v, e = d.radial_velocity.values, d.radial_velocity_error.values
    x = np.linspace(0, 1, 300); ya, yb = g - KA * np.sin(2 * np.pi * x), g + KB * np.sin(2 * np.pi * x); lim = (g - 105, g + 105); out_ = (v < lim[0]) | (v > lim[1])
    a.errorbar(ph[~out_], v[~out_], e[~out_], fmt="o", ms=5, color="#7a7a7a", mec="white", mew=.6, ecolor="#c2c2c2", elinewidth=1, zorder=2); a.plot(x, ya, color=A, lw=2, zorder=3); a.plot(x, yb, color=B, lw=2, zorder=3)
    for p_, v_ in zip(ph[out_], v[out_]): a.annotate(f"{v_:+.0f}", (p_, lim[0] + 9 if v_ < g else lim[1] - 9), ha="center", va="center", fontsize=8.5, color=INK2); a.plot(p_, lim[0] + 2.5 if v_ < g else lim[1] - 2.5, "v" if v_ < g else "^", ms=5, color="#7a7a7a", clip_on=False)
    a.text(.25, g - KA - 17, "star A", ha="center", va="top", bbox=dict(fc="white", ec="none", pad=1, alpha=.8)); a.text(.25, g + KB + 17, "star B", ha="center", va="bottom", bbox=dict(fc="white", ec="none", pad=1, alpha=.8))
    a.set_title(f"{n.capitalize()}: {txt}", loc="left", fontsize=11.5, fontweight="bold"); a.set_xlabel(f"Orbital phase (one orbit = {per}; eclipses at 0 and 0.5)"); a.set_xlim(-.01, 1.01); a.set_ylim(*lim); a.grid(color=GRID, lw=.6); a.set_axisbelow(True)
    Z, R = S.load(n); s = S.fit(n, Z, R); y, rq = s[0], s[2]; ns = R["s"].max() + 1; good = ~np.isin(R["g"], [h for h in np.unique(R["g"]) if np.std(rq[R["g"] == h]) > 2.5]); a = ax[1, j]; H = P / 2; T5 = T - 2400000.5; off = y[7+ns:][R["s"]] / 1440; m = (R["t"] - T5 - off) / H; c = np.round(m); r = y[0] / 2; L = y[7:7+ns][R["s"]]
    for o, col, lab, dn in ((0, A, "star A eclipsed", 0), (1, B, "star B eclipsed", .12)):
        i = good & (c % 2 == o); a.plot((m - c)[i] * H * 1440, (R["f"][i] - L[i]) / (1 - L[i]) - dn, "o", ms=3.6, color=col, mec="white", mew=.4, zorder=2)
        u = np.linspace(-125, 125, 400); tt = T5 + o * H + u / 1440; mod = np.mean([S.flux(tt + b, P, T5, r, r, y[1], y[2], (.155, .45), y[5] * 1e-3) for b in S.SUB], 0); a.plot(u, mod - dn, color=INK, lw=1.3, zorder=3); a.text(-123, 1 - dn - (.016 if j == 0 else .010), lab, va="top", bbox=dict(fc="white", ec="none", pad=1, alpha=.8))
    a.grid(color=GRID, lw=.6); a.set_axisbelow(True); a.set_xlim(-128, 128); a.set_ylim(*((.58, 1.03) if j == 0 else (.74, 1.03))); a.set_xlabel("Minutes from mid-eclipse"); a.set_title(f"TESS eclipses: mean radius {('0.26', '0.34')[j]} solar radii", loc="left", fontsize=10.5)
    for w in ax[:, j]: w.spines[["top", "right"]].set_visible(False)
ax[0, 0].set_ylabel("Velocity (km/s)"); ax[1, 0].set_ylabel("Brightness, stray light removed\n(lower set shifted by 0.12)")
fig.text(.012, .985, "Both stars of each pair move in step with the eclipses", fontsize=13.5, fontweight="bold", va="top"); fig.text(.012, .952, "Lines: orbits fitted to Gaia's spectra. Grey points: Gaia's own velocity for each visit, which assumes a single star, so each follows one star\nor falls between the two. Black curves: fitted eclipses.", fontsize=9.3, color=INK2, va="top", linespacing=1.35)
fig.subplots_adjust(left=.085, right=.985, top=.855, bottom=.065, hspace=.33, wspace=.17); out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(M.H, "../../assets/masses-and-sizes/orbits.webp"); fig.savefig(out, dpi=110, pil_kwargs=dict(quality=84))
