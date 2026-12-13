"""Canaried catalogue checks for Gaia DR4 4422243433432653824 (RA 231.19722, Dec +3.98379), plus overluminosity.
ZTF periodic variables (Chen+2020, J/ApJS/249/18) via the VizieR CfA mirror, canary: the catalogue's own first row
re-queried by position. VSX via VizieR B/vsx, canary Algol. SIMBAD via Harvard mirror, canary Algol."""
import numpy as np, pandas as pd, astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier
from astroquery.simbad import Simbad
from astroquery.gaia import Gaia
V = Vizier(columns=["**"], row_limit=50, vizier_server="vizier.cfa.harvard.edu")
T = SkyCoord(231.19722, 3.98379, unit="deg")
def cone(cat, c, r):
    try: res = V.query_region(c, radius=r * u.arcsec, catalog=cat); return res[0].to_pandas() if len(res) else pd.DataFrame()
    except Exception as e: return "ERROR " + repr(e)[:100]
# ZTF Chen+2020 canary: take first row from a small box elsewhere, re-query its position
try:
    first = V.query_constraints(catalog="J/ApJS/249/18/table2", RAJ2000="<10", DEJ2000="0 .. 2")[0].to_pandas().iloc[0]
    ra_c = [c for c in first.index if c.startswith("RA")][0]; de_c = [c for c in first.index if c.startswith("DE")][0]
    can = cone("J/ApJS/249/18/table2", SkyCoord(first[ra_c], first[de_c], unit="deg"), 2)
    print("ZTF Chen+2020 canary:", "ok" if isinstance(can, pd.DataFrame) and len(can) else can)
except Exception as e: print("ZTF canary ERROR", repr(e)[:120])
z = cone("J/ApJS/249/18/table2", T, 5); print("ZTF Chen+2020 target (5\"):", z if isinstance(z, str) else (z.to_string() if len(z) else "no match"))
can = cone("B/vsx/vsx", SkyCoord(47.04221, 40.95565, unit="deg"), 10); print("VSX canary Algol:", "ok" if isinstance(can, pd.DataFrame) and len(can) else can)
v = cone("B/vsx/vsx", T, 10); print("VSX target (10\"):", v if isinstance(v, str) else (v[["Name", "Type", "Period"]].to_string() if len(v) else "no match"))
S = Simbad(); S.server = "simbad.harvard.edu"
try:
    print("SIMBAD canary:", len(S.query_region(SkyCoord(47.04221, 40.95565, unit="deg"), radius=5 * u.arcsec)) > 0)
    s = S.query_region(T, radius=10 * u.arcsec); print("SIMBAD target (10\"):", "no match" if s is None or len(s) == 0 else s)
except Exception as e: print("SIMBAD ERROR", repr(e)[:150])
# overluminosity: Gaia DR3 stars within 50 pc, same colour, good astrometry
t = Gaia.launch_job("SELECT phot_g_mean_mag + 5 + 5*LOG10(parallax/1000) AS mg FROM gaiadr3.gaia_source WHERE parallax > 20 AND parallax_over_error > 20 AND ruwe < 1.2 AND bp_rp BETWEEN 3.42 AND 3.54").get_results().to_pandas()
t.columns = [c.lower() for c in t.columns]; mg = 16.5157 + 5 + 5 * np.log10(13.4622 / 1000)
print(f"target M_G = {mg:.2f}; {len(t)} stars with BP-RP 3.42-3.54: median M_G {t.mg.median():.2f}, 16-84%: {t.mg.quantile(.16):.2f}-{t.mg.quantile(.84):.2f}; target is {t.mg.median()-mg:.2f} mag brighter than the median")
