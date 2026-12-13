"""Folded ZTF light curve of Gaia DR4 4422243433432653824 at P = 1.3843987 d -> assets/fold.webp"""
import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
d = pd.read_csv(next(f for f in [__import__("pathlib").Path(__file__).with_name("ztf_4422243433432653824.csv"), __import__("pathlib").Path("data/ztf_4422243433432653824.csv")] if f.exists()))
d["hmjd"] = d.hjd - 2400000.5   # heliocentric times (HJD - 2400000.5); ZTF mjd is at Earth
d = d[d.catflags == 0]
P, T0 = 1.3843987, 59340.32941
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True, gridspec_kw=dict(width_ratios=[2, 1]))
cols = {"zg": "#16a34a", "zr": "#dc2626", "zi": "#7c3aed"}
for band in ("zg", "zr", "zi"):
    b = d[d.filtercode == band]; ph = ((b.hmjd - T0) / P + .25) % 1 - .25; mm = b.mag - np.median(b.mag)
    ax[0].plot(ph, mm, ".", ms=2.5, color=cols[band], alpha=.6, label=f"ZTF {band[1]} ({len(b)})")
    for a, c in ((ax[1], 0),):
        w = np.abs(ph - c) < .06; a.plot((ph[w] - c) * P * 24 * 60, mm[w], ".", ms=4, color=cols[band], alpha=.7)
    w2 = np.abs(ph - .5) < .06
ax[0].invert_yaxis(); ax[0].set_xlabel("orbital phase (P = 1.3843987 d)"); ax[0].set_ylabel("Δ mag (relative to median)")
ax[0].legend(fontsize=7, loc="lower center", ncol=3); ax[0].set_title("Gaia DR4 4422243433432653824 · ZTF 2018–2025", fontsize=9)
ax[1].set_xlabel("minutes from primary minimum"); ax[1].set_title("primary eclipse", fontsize=9)
fig.tight_layout(); fig.savefig("assets/fold.png", dpi=110); Image.open("assets/fold.png").save("assets/fold.webp", quality=85)
import os; print(os.path.getsize("assets/fold.webp"))
