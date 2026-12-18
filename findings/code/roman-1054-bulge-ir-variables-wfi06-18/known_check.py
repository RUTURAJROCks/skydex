"""Known-object check for a candidate list. Every service is canaried; errors are logged, never treated as no-match.
Usage: known_check.py candidates.csv out_log.csv"""
import sys, warnings, datetime as dt, pandas as pd, astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier
sys.path.insert(0, "."); from roman_agent import known
warnings.filterwarnings("ignore")
MIRRORS = ["vizier.cfa.harvard.edu", "vizier.idia.ac.za", "vizier.cds.unistra.fr"]  # IDIA added 2026-12-15 (cloud)
EXTRA = {  # VizieR catalogs: (catalog, radius arcsec, canary ra, dec, canary label)
    "VVV DR4.2 (II/376)": ("II/376", 1.0, 266.5700, -29.1823, "OGLE-BLG-ECL-098452 field star"),
    "VIRAC (II/364)": ("II/364", 1.0, 266.5700, -29.1823, "OGLE-BLG-ECL-098452 field star"),
    "Dong+2017 GC variables (J/MNRAS/470/3427)": ("J/MNRAS/470/3427", 1.0, 266.4168, -29.0078, "Sgr A* region"),
    "OGLE bulge periodic (II/213)": ("II/213", 2.0, None, None, None),
}
def viz(cat, ra, dec, r):
    err = None
    for m in MIRRORS:
        try:
            t = Vizier(row_limit=20, vizier_server=m, columns=["*"]).query_region(SkyCoord(ra*u.deg, dec*u.deg), radius=r*u.arcsec, catalog=cat)
            return [] if not t else [str(list(row)[:3]) for row in t[0]]
        except Exception as e: err = e
    raise err
canary_ok = {}
for name, (cat, r, cra, cdec, lab) in EXTRA.items():
    if cra is None: canary_ok[name] = None; continue
    try: canary_ok[name] = len(viz(cat, cra, cdec, 30)) > 0
    except Exception as e: canary_ok[name] = False
print("canaries:", {**{s: known.canary(s) for s in ["simbad", "gaia", "vsx"]}, **canary_ok})
c = pd.read_csv(sys.argv[1])
def one_star(r):
    rows = []
    for s, rad in [("simbad", 2), ("gaia", 1), ("vsx", 5)]:
        for row in known.check(r.ra, r.dec, services=(s,), radius_arcsec=rad):
            rows.append({"star": r.star, "radius_arcsec": rad, **row})
    for name, (cat, rad, *_ ) in EXTRA.items():
        row = dict(star=r.star, service=name, ra=r.ra, dec=r.dec, radius_arcsec=rad, queried_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        if canary_ok[name] is False:
            rows.append({**row, "status": "error", "detail": "canary failed"}); continue
        try:
            hits = viz(cat, r.ra, r.dec, rad)
            rows.append({**row, "status": "match" if hits else "no-match", "detail": "; ".join(hits[:2])[:200],
                         "canary": "none available (coverage unknown)" if canary_ok[name] is None else "ok"})
        except Exception as e:
            rows.append({**row, "status": "error", "detail": repr(e)[:150]})
    return rows
# 2026-12-15 (cloud): stars run in 6 threads (same queries; speed only, ~1.6 min/star serially)
import concurrent.futures as _cf
rows = []
with _cf.ThreadPoolExecutor(6) as _ex:
    for _i, _rs in enumerate(_ex.map(one_star, list(c.itertuples())), 1):
        rows += _rs
        if _i % 10 == 0: print(f"{_i}/{len(c)} stars", flush=True)
log = pd.DataFrame(rows); log.to_csv(sys.argv[2], index=False)
print(log.pivot_table(index="star", columns="service", values="status", aggfunc="first").to_string())
