"""R1007-01 known-object check with a canary on every path (cloud 2026-12-15), plus BJD_TDB of the ephemeris T0.
Each service is first queried at a known object that it must return; a failed canary makes that row 'error'.
Output: r01_known_check_log.csv (same folder)."""
import datetime as dt, os, pandas as pd, astropy.units as u
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.time import Time
from astroquery.gaia import Gaia
from astroquery.simbad import Simbad
from astroquery.mast import Catalogs
from astroquery.ipac.irsa import Irsa
from astroquery.vizier import Vizier
RA, DEC = 294.190497, 46.322512; T = SkyCoord(RA, DEC, unit="deg")
CAN = SkyCoord(294.3299158509725, 46.48274384462821, unit="deg")   # R1007-08: Gaia DR3/DR4 + PS1 source, same field
V = Vizier(columns=["*"], row_limit=50); V.VIZIER_SERVER = "vizier.cfa.harvard.edu"   # CDS primary returns 404 from here
import sys; sys.path.insert(0, "."); from roman_agent import known   # SIMBAD/VSX with mirror fallback and canaries
def gaia(tab, c, r):
    return len(Gaia.launch_job(f"SELECT source_id FROM {tab} WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({c.ra.deg},{c.dec.deg},{r/3600}))").get_results())
def viz(cat, c, r):
    res = V.query_region(c, radius=r * u.arcsec, catalog=cat); return sum(len(t) for t in res)
SERV = {
  "Gaia DR3 gaia_source 5\"": (lambda c: gaia("gaiadr3.gaia_source", c, 5), CAN),
  "Gaia DR4 gaia_source 5\"": (lambda c: gaia("gaiadr4.gaia_source", c, 5), CAN),
  "SIMBAD 2 arcsec (roman_agent.known, canary theta1 Ori C)": (lambda c: known.check(c.ra.deg, c.dec.deg, services=("simbad",), radius_arcsec=2), "known"),
  "AAVSO VSX 5 arcsec (roman_agent.known, canary Betelgeuse)": (lambda c: known.check(c.ra.deg, c.dec.deg, services=("vsx",), radius_arcsec=5), "known"),
  "Pan-STARRS1 DR2 mean 3\"": (lambda c: len(Catalogs.query_region(c, radius=3 * u.arcsec, catalog="Panstarrs", data_release="dr2", table="mean")), CAN),
  "CatWISE2020 4\"": (lambda c: len(Irsa.query_region(c, catalog="catwise_2020", spatial="Cone", radius=4 * u.arcsec)), CAN),
}
rows = []
for name, (fn, can) in SERV.items():
    row = dict(service=name, queried_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
    try:
        if can == "known":
            r = fn(T)[0]; rows.append({**row, "status": r["status"], "n": None, "canary": r["canary"] + ("" if r["status"] != "error" else " FAILED")})
            print(rows[-1], flush=True); continue
        else:
            n = fn(can); row.update(canary=f"ok ({n} rows)" if n else "FAILED")
            if not n: rows.append({**row, "status": "error", "n": None}); continue
        n = fn(T); rows.append({**row, "status": "match" if n else "no-match", "n": n})
    except Exception as e: rows.append({**row, "status": "error", "n": None, "canary": repr(e)[:120]})
    print(rows[-1], flush=True)
ps = Catalogs.query_region(T, radius=1 * u.arcsec, catalog="Panstarrs", data_release="dr2", table="stack").to_pandas()
if len(ps): print("PS1 stack:", ps[[c for c in ps.columns if c.endswith("PSFMag") and not c.endswith("ErrPSFMag")]].iloc[0].round(2).to_dict())
pd.DataFrame(rows).to_csv(os.path.join(os.path.dirname(__file__), "r01_known_check_log.csv"), index=False)
# T0: exposure-start UTC + 33.2 s (half of 66.41 s exposure) -> BJD_TDB (barycentric, geocentric approximation:
# Roman at L2 is ~1.5e6 km from Earth = up to 5 s light time, below the 0.1 min fit error)
t = Time("2026-11-14T13:24:32.9", scale="utc") + 33.2 * u.s
ltt = t.light_travel_time(T, kind="barycentric", location=EarthLocation.from_geocentric(0, 0, 0, unit=u.m))
print("T0 mid-exposure BJD_TDB =", round((t.tdb + ltt).jd, 5), "  barycentric correction (min):", round(ltt.to(u.min).value, 2))
