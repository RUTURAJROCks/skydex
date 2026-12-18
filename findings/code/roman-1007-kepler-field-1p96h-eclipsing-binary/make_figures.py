"""Figures and light-curve table for the R1007-01 draft. Run from roman-agent/ after scripts/p1007_targets.py build."""
import numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
ID = "roman-1007-kepler-field-1p96h-eclipsing-binary"; A = f"findings-drafts/assets/{ID}"; C = f"findings-drafts/code/{ID}"
L = pd.read_parquet("data/p1007_target_lc.parquet")
L = L[(L.cand == "R1007-01") & np.isfinite(L.mag_cal) & (L.n_comp >= 5) & L.t.notna()].copy()
L["t"] = pd.to_datetime(L.t); L["th"] = (L.t - pd.Timestamp("2026-11-14 12:17:32")).dt.total_seconds() / 3600
L["dmag"] = L.groupby("filt").mag_cal.transform(lambda m: m - m.median())
P = 1.95582; T0h = (pd.Timestamp("2026-11-14 13:24:32.9") - pd.Timestamp("2026-11-14 12:17:32")).total_seconds() / 3600
L["phase"] = ((L.th - T0h) / P + 0.5) % 1 - 0.5; L["phase2"] = ((L.th - T0h) / (2 * P) + 0.25) % 1 - 0.25
L[["t", "filt", "det", "exp", "mag", "err", "mag_cal", "n_comp", "dmag", "phase"]].assign(t=L.t.dt.strftime("%Y-%m-%dT%H:%M:%S.%f")).to_csv(f"{C}/lightcurve_R1007-01.csv", index=False, float_format="%.5f")
cols = dict(zip(["f062", "f087", "f106", "f129", "f146", "f158", "f184", "f213"], plt.cm.viridis(np.linspace(0, 0.95, 8))))
fig, ax = plt.subplots(1, 3, figsize=(12, 3.4))
for f, b in L.groupby("filt"):
    ax[0].plot(b.th, b.dmag, ".", ms=3, color=cols[f], label=f.upper())
    ax[1].plot(b.phase, b.dmag, ".", ms=3, color=cols[f]); ax[2].plot(b.phase2, b.dmag, ".", ms=3, color=cols[f])
ax[0].set_xlabel("hours since 2026-11-14 12:17:32 UTC"); ax[1].set_xlabel(f"phase, P = {P:.4f} h"); ax[2].set_xlabel(f"phase, 2P = {2*P:.4f} h")
for a in ax: a.invert_yaxis(); a.set_ylabel("Δmag (per-filter median)")
ax[0].legend(fontsize=6, ncol=4, loc="lower left"); fig.suptitle("Roman program 1007 · R1007-01 (RA 294.19050, Dec +46.32251) · 8 filters, 434 points", fontsize=9)
plt.tight_layout(); plt.savefig("/tmp/fold.png", dpi=110); plt.close()
Image.open("/tmp/fold.png").convert("RGB").save(f"{A}/lightcurve_fold.webp", quality=82)
fig, axs = plt.subplots(2, 3, figsize=(6, 4.2))
for i, k in enumerate((0, 2)):
    a = np.load(f"data/stamps_1007/R1007-01_{k}_in.npy").astype(float); b = np.load(f"data/stamps_1007/R1007-01_{k}_out.npy").astype(float)
    a -= np.nanmedian(a); b -= np.nanmedian(b); v = np.nanpercentile(b, 99.7)
    for j, (im, t) in enumerate(((b, "out of eclipse"), (a, "in eclipse"), (b - a, "out − in"))):
        axs[i, j].imshow(im, origin="lower", cmap="gray", vmin=-0.1 * v, vmax=v); axs[i, j].set_title(t, fontsize=7); axs[i, j].axis("off")
fig.suptitle("R1007-01 · Roman WFI01 F087 L2 images, 2026-11-15 (25×25 px = 2.75″, detector frame)", fontsize=7)
plt.tight_layout(); plt.savefig("/tmp/st.png", dpi=110); plt.close()
Image.open("/tmp/st.png").convert("RGB").save(f"{A}/stamps_in_out.webp", quality=82)
b = np.load("data/stamps_1007/R1007-01_0_out.npy").astype(float); b -= np.nanmedian(b)
im = np.clip(np.arcsinh(b / np.nanstd(b) / 2) / np.arcsinh(np.nanpercentile(b, 99.8) / np.nanstd(b) / 2), 0, 1)
Image.fromarray((im * 255).astype(np.uint8)).resize((400, 400), Image.NEAREST).save(f"{A}/cutout.webp", quality=85)
print(L.groupby("filt").size().to_dict())
