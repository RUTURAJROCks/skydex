"""Star 3's neighbour at the eclipse times, brightness against stars of the same colour, and the size of a dark companion."""
import os, numpy as np, pandas as pd
from measure import E, H
P, T, _ = E[1156578862533833088]
for n, f in (("star 3", "ztf_1156578862533833088.csv"), ("neighbour 1156578862533832960", "ztf_neighbour_1156578862533832960.csv")):
    d = pd.read_csv(f"{H}/{f}"); d = d[d.filtercode == "zr"]; x = np.abs((d.t - T + P / 2) % P - P / 2) * 1440; o = d.dm[x > 70]
    print(f"{n}: ZTF r change within 20 min of mid-eclipse {d.dm[x < 20].median()-o.median():+.3f} +- {1.253*1.4826*np.median(np.abs(o-o.median()))/(x < 20).sum()**.5:.3f} mag (n={(x < 20).sum()})")
m = pd.read_csv(f"{H}/gaia_50pc_comparison.csv"); m["M"] = m.g + 5 * np.log10(m.plx / 100)
for n, g, p, c in (("star 1", 13.7804, 17.2276, 2.4245), ("star 2", 16.4943, 15.536, 3.5549), ("star 3", 14.2163, 11.4351, 2.5903), ("neighbour of star 3", 14.7127, 11.5403, 2.6948)):
    M = m.M[(np.abs(m.c - c) < .05) & m.M.between(7, 15)]; a = g + 5 * np.log10(p / 100)
    print(f"{n}: M_G {a:.2f}, {len(M)} comparison stars, 16/50/84% {np.round(np.percentile(M, [16, 50, 84]), 2)}: {M.median()-a:+.2f} mag brighter than the median")
k = np.sqrt(1 - 10 ** (-.4 * .115)); print(f"dark companion of star 3: radius ratio >= {k:.2f}; for a 0.42-0.45 solar-radius star >= {k*.42*9.73:.2f}-{k*.45*9.73:.2f} Jupiter radii")
