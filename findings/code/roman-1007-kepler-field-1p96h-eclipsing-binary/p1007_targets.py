"""Program 1007, cloud session 2026-12-15: rebuild light curves for the 39 candidates only (the Mac's full per-filter
parquets were not copied). Streams the same column-projected L4 catalogs as scripts/fetch_1007.py (all 18 detectors x
68 exposures x 8 filters), keeps rows within 90" of any candidate, then builds differential light curves:
  - star = nearest source within 0.15" of the candidate position (astrometric offsets between catalogs are < 0.03");
  - comparison stars = sources within 90" with det_significance > 50, clean flags (as fetch/p1007 strict tier, plus 2048/4096
    allowed as in the relaxed tier), matched to the first catalog they appear in (0.15");
  - per-catalog zero point = median(comparison mag - comparison star's median mag) over >= 5 comparison stars.
Output: data/p1007_targets_raw.parquet (all kept rows), data/p1007_target_lc.parquet (cand, filt, det, visit, exp, t, mag,
err, zp, x, y, key). Exposure start times come from the catalogs' L2 wcs/timeline via data.catalogs() key order and
scripts/timeline.py output when available; otherwise from the visit/exposure ids (ordering only).
Usage: uv run python scripts/p1007_targets.py [fetch|build]"""
import sys, time, concurrent.futures as cf
import numpy as np, pandas as pd, pyarrow.fs as pfs, pyarrow.parquet as pq
sys.path.insert(0, ".")
from roman_agent import data

OUT = data.ROOT / "data"
fs = pfs.S3FileSystem(anonymous=True, region="us-east-1")
COLS = ["ra", "dec", "psf_flux", "psf_flux_err", "x_psf", "y_psf", "det_significance", "is_extended", "image_flags",
        "warning_flags", "psf_flags", "nn_distance"]
C = pd.read_csv(OUT / "candidates_1007_final.csv")
CRA, CDEC = np.radians(C.ra.values), np.radians(C.dec.values)
R_KEEP = 90 / 3600


def keep_near(df):
    ra, dec = np.radians(df.ra.values), np.radians(df.dec.values)
    keep = np.zeros(len(df), bool)
    for a, d in zip(CRA, CDEC):
        cosd = np.sin(dec) * np.sin(d) + np.cos(dec) * np.cos(d) * np.cos(ra - a)
        keep |= np.degrees(np.arccos(np.clip(cosd, -1, 1))) < R_KEEP
    return df[keep]


def read(key):
    for attempt in range(5):
        try:
            df = pq.read_table("stpubdata/" + key, columns=COLS, filesystem=fs).to_pandas(); break
        except Exception:
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))
    df = keep_near(df[df.det_significance > 10]).copy()
    m = data.parse(key)
    df["filt"], df["det"], df["visit"], df["exp"], df["key"] = m["filt"], int(m["det"]), m["visit"], int(m["exp"]), key
    return df


def fetch():
    cat = data.catalogs("1007")
    print("catalogs:", len(cat), cat.filt.value_counts().to_dict(), flush=True)
    parts, t0 = [], time.time()
    with cf.ThreadPoolExecutor(12) as ex:
        for i, df in enumerate(ex.map(read, cat.key), 1):
            parts.append(df)
            if i % 500 == 0:
                print(f"  {i}/{len(cat)} {time.time() - t0:.0f}s", flush=True)
    raw = pd.concat(parts, ignore_index=True)
    raw.to_parquet(OUT / "p1007_targets_raw.parquet")
    print("raw rows", len(raw), flush=True)


def sep_arcsec(ra1, dec1, ra2, dec2):
    return np.hypot((ra1 - ra2) * np.cos(np.radians(dec2)), dec1 - dec2) * 3600


def build():
    from scipy.spatial import cKDTree
    raw = pd.read_parquet(OUT / "p1007_targets_raw.parquet")
    raw = raw[(raw.psf_flux > 0) & (raw.warning_flags == 0) & ((raw.image_flags & ~(4 | 2048 | 4096)) == 0)
              & raw.psf_flags.isin([0, 1]) & ~raw.is_extended].copy()
    raw["mag"] = -2.5 * np.log10(raw.psf_flux); raw["err"] = 1.0857 * raw.psf_flux_err / raw.psf_flux
    tl = pd.read_csv(OUT / "timeline_1007_wfi01.csv")   # all detectors share exposure times
    tmap = dict(zip(tl.key.str.replace("_wfi01_", "_"), pd.to_datetime(tl.start)))
    out = []
    for c in C.itertuples():
        cosd = np.cos(np.radians(c.dec))
        near = raw[(np.abs(raw.dec - c.dec) < 0.026) & (np.abs(raw.ra - c.ra) * cosd < 0.026)].copy()
        near["x"] = (near.ra - c.ra) * cosd * 3600; near["yy"] = (near.dec - c.dec) * 3600
        near["d"] = np.hypot(near.x, near.yy); near = near[near.d < 90]
        for filt, g in near.groupby("filt"):
            ref = g[(g.det_significance > 50) & (g.d > 3) & (g.nn_distance > 1.0)].sort_values("det_significance", ascending=False)
            # de-duplicate reference stars (same star in many catalogs) on a 0.3" grid, keep up to 200
            refl = []
            if len(ref):
                tr = None; pts = []
                for x, y in zip(ref.x.values, ref.yy.values):
                    if tr is not None and tr.query([x, y], distance_upper_bound=0.3)[0] < 0.3:
                        continue
                    pts.append((x, y)); tr = cKDTree(np.array(pts))
                    if len(pts) >= 200: break
                refl = np.array(pts)
            if len(refl) < 5:
                continue
            tree = cKDTree(refl)
            dd, jj = tree.query(np.c_[g.x.values, g.yy.values], distance_upper_bound=0.15)
            g = g.assign(ref_j=np.where(np.isfinite(dd), jj, -1))
            comp = g[g.ref_j >= 0]
            # per catalog: one row per reference star (closest)
            comp = comp.assign(dd=dd[g.ref_j.values >= 0]).sort_values("dd").drop_duplicates(["key", "ref_j"])
            M = comp.pivot_table(index="key", columns="ref_j", values="mag")
            med = M.median(axis=0)
            D = M - med
            zp = D.median(axis=1); ncomp = D.notna().sum(axis=1)
            st = g[g.d < 0.15].sort_values("d").drop_duplicates("key").set_index("key")
            for key in M.index:
                r0 = st.loc[key] if key in st.index else None
                k0 = g[g.key == key].iloc[0]
                out.append(dict(cand=c.cand, filt=filt, key=key, det=int(k0.det), visit=k0.visit, exp=int(k0.exp),
                                mag=float(r0.mag) if r0 is not None else np.nan, err=float(r0.err) if r0 is not None else np.nan,
                                x=float(r0.x_psf) if r0 is not None else np.nan, y=float(r0.y_psf) if r0 is not None else np.nan,
                                zp=float(zp[key]) if ncomp[key] >= 5 else np.nan, n_comp=int(ncomp[key])))
        print(c.cand, flush=True)
    L = pd.DataFrame(out)
    L["mag_cal"] = L.mag - L.zp
    L["t"] = [tmap.get(f"{v}_{e:04d}_{f.lower()}") for v, e, f in zip(L.visit, L.exp, L.filt)]
    print("rows without time:", int(L.t.isna().sum()), flush=True)
    L.to_parquet(OUT / "p1007_target_lc.parquet")
    print(L.groupby("cand").mag_cal.count().to_string(), flush=True)


if __name__ == "__main__":
    {"fetch": fetch, "build": build}[sys.argv[1]]()
