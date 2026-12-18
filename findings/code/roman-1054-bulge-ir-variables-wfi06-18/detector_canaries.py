"""Known variables on each detector, as blind canaries: OGLE-IV bulge ECL (J/AcA/66/405), OGLE-IV RR Lyrae (J/AcA/64/177),
VSX (B/vsx), via the VizieR CfA mirror. For each catalogued star inside the detector footprint: nearest Roman star,
its eta, whether it passed the group cut. Usage: python scripts/detector_canaries.py 02 03 ... -> data/canaries_1054.csv"""
import sys
import numpy as np, pandas as pd, astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier
from scipy.spatial import cKDTree
V = Vizier(row_limit=-1, columns=["**", "_RAJ2000", "_DEJ2000"], vizier_server="vizier.cfa.harvard.edu")
rows = []
for det in sys.argv[1:]:
    st = pd.read_parquet(f"data/stars_1054_wfi{det}_sat.parquet").reset_index()
    vs = pd.read_parquet(f"data/varstats_1054_wfi{det}_sat.parquet"); gc = pd.read_parquet(f"data/group_control_1054_wfi{det}_sat.parquet")
    ra0, de0 = st.ra.median(), st.dec.median(); xy = lambda r, d: np.c_[(r - ra0) * np.cos(np.radians(de0)) * 3600, (d - de0) * 3600]
    tree = cKDTree(xy(st.ra.values, st.dec.values)); xyall = xy(st.ra.values, st.dec.values)
    rad = np.hypot(*xyall.T).max() / 60 + 0.2
    for cat in ("J/AcA/66/405", "J/AcA/64/177", "B/vsx"):
        try:
            res = V.query_region(SkyCoord(ra0, de0, unit="deg"), radius=rad * u.arcmin, catalog=cat)
        except Exception as e:
            print(det, cat, "ERROR", e); continue
        for t in res:
            df = t.to_pandas()
            for _, r in df.iterrows():
                p = xy(np.array([r["_RAJ2000"]]), np.array([r["_DEJ2000"]]))
                if not (xyall[:, 0].min() < p[0, 0] < xyall[:, 0].max() and xyall[:, 1].min() < p[0, 1] < xyall[:, 1].max()):
                    continue
                d, k = tree.query(p); star = int(st.star.iloc[k[0]]) if "star" in st else int(k[0])
                v = vs[vs.star == star]; g = gc[gc.star == star]
                name = next((str(r[c]) for c in ("Name", "OGLE-ID", "ID", "OGLE") if c in r and str(r[c]) != "nan"), "?")
                per = next((r[c] for c in ("Period", "Per", "P", "period") if c in r), np.nan)
                rows.append(dict(det=det, catalog=cat, name=name, period=per, typ=r.get("Type", r.get("VarType", "")), roman_star=star,
                                 sep_arcsec=round(float(d[0]), 3), eta=float(v.eta.iloc[0]) if len(v) else np.nan,
                                 pass_group_cut=bool(g.pass_group_cut.iloc[0]) if len(g) else None))
    print(det, "done", flush=True)
R = pd.DataFrame(rows); R.to_csv("data/canaries_1054.csv", index=False)
print(R.to_string())
