"""Numbers to support the visual stamp inspection (WFI06-18): for each candidate's bright and faint stamps, the count of
non-finite pixels and of pixels above 0.5x the target peak (other than the target core, r > 2.5 px) within 5 px, and the local
sky (6-10 px annulus median) in each stamp. Usage: python scripts/stamp_metrics_wfi06_18.py 06 [07 ...] -> data/stamp_metrics_wfi06-18.csv"""
import sys, pathlib, numpy as np, pandas as pd
rows = []
for det in sys.argv[1:]:
    sd = pathlib.Path(f"data/stamps_1054_wfi{det}")
    for s in pd.read_csv(f"data/pixcheck_1054_wfi{det}.csv").star:
        r = dict(det=det, star=s, id=f"{det}-{s}")
        for lab in ("max", "min"):
            a = np.load(sd / f"{s}_{lab}.npy").astype(float); cy, cx = 12, 12
            if a.shape != (25, 25): r[f"{lab}_shape"] = str(a.shape)
            yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; d = np.hypot(xx - cx, yy - cy)
            core = np.nanmax(a[d <= 1.5])
            r[f"{lab}_nonfinite_r5"] = int((~np.isfinite(a[d <= 5])).sum())
            r[f"{lab}_bright_r5"] = int(((a > 0.5 * core) & (d > 2.5) & (d <= 5)).sum())
            r[f"{lab}_sky"] = float(np.nanmedian(a[(d >= 6) & (d <= 10)]))
            r[f"{lab}_peak"] = float(core)
            ring = (d > 2.5) & (d <= 6)
            r[f"{lab}_nb6_ratio"] = float(np.nanmax(np.where(ring, a, np.nan)) - r[f"{lab}_sky"]) / max(core - r[f"{lab}_sky"], 1e-3)
        r["sky_ratio"] = max(r["max_sky"], r["min_sky"]) / max(min(r["max_sky"], r["min_sky"]), 1e-3)
        rows.append(r)
R = pd.DataFrame(rows); p = pathlib.Path("data/stamp_metrics_wfi06-18.csv")
if p.exists(): old = pd.read_csv(p, dtype={"det": str}); R = pd.concat([old[~old.det.isin(R.det)], R])
R.to_csv(p, index=False); print(R[R.det.isin(sys.argv[1:])].round(2).to_string(index=False))
