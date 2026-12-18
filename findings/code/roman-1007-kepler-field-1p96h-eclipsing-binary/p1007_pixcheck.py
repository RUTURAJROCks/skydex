"""Pixel check for 1007 candidates (cloud 2026-12-15), same rule as roman_agent.pixcheck for 1054: aperture photometry
(r = 2, 3 px; sky = median of a 6-10 px annulus) on the L2 cal images. For each candidate, the 3 faintest points
(largest residual from their filter-block median) are each paired with the out-of-eclipse exposure (|residual| < 0.05
mag) of the same detector and filter that is nearest in time. Catalog ratio = raw flux ratio out/in from the L4 mags.
Pass per pair: (pixel ratio - 1) >= 0.5 x (catalog ratio - 1) at both radii. Candidate passes if >= 2 of 3 pairs pass.
Images are downloaded, measured, stamped (25x25) and deleted.
Output: data/p1007_pixcheck.csv, data/stamps_1007/<cand>_<i>_{in,out}.npy"""
import sys, socket, time, urllib.request, concurrent.futures as cf
import numpy as np, pandas as pd, asdf
sys.path.insert(0, ".")
from roman_agent import data
def aper(img, x, y, r):
    """roman_agent.pixcheck.aper with the stamp slice clipped to the image (a candidate near the edge crashed it)."""
    x0, y0 = int(round(x)), int(round(y)); H, W = img.shape
    sl = (slice(max(y0 - 12, 0), min(y0 + 13, H)), slice(max(x0 - 12, 0), min(x0 + 13, W)))
    sub = img[sl]; yy, xx = np.mgrid[sl[0], sl[1]]; d = np.hypot(xx - x, yy - y)
    sky = np.nanmedian(sub[(d >= 6) & (d <= 10)])
    return float(np.nansum(sub[d <= r] - sky))
socket.setdefaulttimeout(60)
CANDS = sys.argv[1:] or ["R1007-01", "R1007-02", "R1007-03", "R1007-06", "R1007-07", "R1007-08"]
SD = data.ROOT / "data" / "stamps_1007"; SD.mkdir(exist_ok=True)
L = pd.read_parquet("data/p1007_target_lc.parquet")
L = L[np.isfinite(L.mag_cal) & (L.n_comp >= 5) & L.t.notna()].copy()
L["r"] = L.groupby(["cand", "filt"]).mag_cal.transform(lambda m: m - m.median()); L["tt"] = pd.to_datetime(L.t)
pairs = []
for c in CANDS:
    g = L[L.cand == c]; k = 0
    for _, a in g.sort_values("r", ascending=False).iterrows():
        o = g[(g.det == a.det) & (g.filt == a.filt) & (g.r.abs() < 0.05)]
        if not len(o): continue
        b = o.loc[(o.tt - a.tt).abs().idxmin()]
        pairs.append((c, k, a, b)); k += 1
        if k == 3: break
def key(row): return row.key.replace("/L4/", "/L2/").replace("_cat.parquet", "_cal.asdf")
def fetch(k):
    dest = data.CACHE / k.replace("/", "__"); tmp = dest.with_suffix(".part")
    for i in range(6):
        try: urllib.request.urlretrieve(data.HTTP + k, tmp); tmp.rename(dest); return dest
        except Exception as e: tmp.unlink(missing_ok=True); print("retry", k[-40:], repr(e)[:80], flush=True); time.sleep(10)
    raise RuntimeError(k)
need = {}
for c, k, a, b in pairs:
    for lab, row in (("in", a), ("out", b)): need.setdefault(key(row), []).append((c, k, lab, row.x, row.y))
print(len(pairs), "pairs,", len(need), "images", flush=True)
meas = {}
def one(item):
    k, lst = item; p = fetch(k)
    try:
        with asdf.open(p, lazy_load=True, memmap=False) as af: img = np.asarray(af.tree["roman"]["data"], dtype=np.float32)
        out = []
        for c, i, lab, x, y in lst:
            xi, yi = int(round(x)), int(round(y))
            np.save(SD / f"{c}_{i}_{lab}.npy", img[max(yi - 12, 0):yi + 13, max(xi - 12, 0):xi + 13])
            out.append(((c, i, lab), (aper(img, x, y, 2), aper(img, x, y, 3))))
        return out
    finally: p.unlink(missing_ok=True)
with cf.ThreadPoolExecutor(3) as ex:
    for n, res in enumerate(ex.map(one, need.items()), 1):
        meas.update(dict(res)); print(f"{n}/{len(need)}", flush=True)
rows = []
for c, k, a, b in pairs:
    (i2, i3), (o2, o3) = meas[(c, k, "in")], meas[(c, k, "out")]
    cr = 10 ** (0.4 * (a.mag - b.mag)); p2, p3 = o2 / i2, o3 / i3
    rows.append(dict(cand=c, pair=k, filt=a.filt, det=a.det, t_in=a.t, t_out=b.t, resid_in=round(a.r, 3),
                     catalog_ratio=cr, pixel_ratio_r2=p2, pixel_ratio_r3=p3,
                     pass_pair=bool((p2 - 1) >= 0.5 * (cr - 1) and (p3 - 1) >= 0.5 * (cr - 1))))
R = pd.DataFrame(rows); R.to_csv("data/p1007_pixcheck.csv", index=False)
pd.set_option("display.width", 220); print(R.to_string(index=False))
print(R.groupby("cand").pass_pair.sum())
