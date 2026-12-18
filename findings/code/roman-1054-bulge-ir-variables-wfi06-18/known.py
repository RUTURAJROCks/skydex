"""Known-object checks with canaries.

Every query path is first run on a canary (a position that MUST return a known object).
If the canary fails, results from that path are recorded as "error", never as "no match".
Each call returns a log row so it can go straight into known_check_log.csv.
"""
from __future__ import annotations

import datetime as dt
import warnings

import astropy.units as u
from astropy.coordinates import SkyCoord

warnings.filterwarnings("ignore")

# Canaries: bright, unambiguous objects in each catalog.
CANARIES = {
    "simbad": (83.82208, -5.39111, "theta1 Ori C"),          # Trapezium star
    "gaia": (330.79502, 18.88431, "HD 209458"),              # G~7.5, low proper motion
    "ned": (10.68471, 41.26875, "M31"),
    "vsx": (88.79294, 7.40706, "Betelgeuse"),                 # alf Ori, VSX variable
}


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


# CDS primary servers sometimes 404; fall back to the Harvard/CfA mirrors.
SIMBAD_SERVERS = ["simbad.cds.unistra.fr", "simbad.harvard.edu"]
# 2026-12-15 (cloud): CDS primary /viz-bin/votable returns 404 and most mirrors reset connections from the cloud
# machine; Harvard and IDIA answer. Order: Harvard, IDIA, CDS. Two passes with a pause (robustness only, no rule change).
VIZIER_SERVERS = ["vizier.cfa.harvard.edu", "vizier.idia.ac.za", "vizier.cds.unistra.fr"]


def _with_mirrors(servers, fn, passes=2):
    import time
    err = None
    for k in range(passes):
        for srv in servers:
            try:
                return fn(srv)
            except Exception as e:  # try next mirror
                err = e
        time.sleep(5 * (k + 1))
    raise err


def simbad(ra: float, dec: float, radius_arcsec: float = 5) -> list[str]:
    from astroquery.simbad import SimbadClass

    def q(srv):
        s = SimbadClass()
        s.server = srv
        t = s.query_region(SkyCoord(ra, dec, unit="deg"), radius=radius_arcsec * u.arcsec)
        return [] if t is None else [str(x) for x in t["main_id"]]
    return _with_mirrors(SIMBAD_SERVERS, q)


def gaia(ra: float, dec: float, radius_arcsec: float = 2) -> list[str]:
    from astroquery.gaia import Gaia
    Gaia.ROW_LIMIT = 50
    j = Gaia.cone_search_async(SkyCoord(ra, dec, unit="deg"), radius=radius_arcsec * u.arcsec,
                               table_name="gaiadr3.gaia_source", columns=["source_id", "phot_g_mean_mag"])
    t = j.get_results()
    return [f"Gaia DR3 {s}" for s in t["source_id"]]


def ned(ra: float, dec: float, radius_arcsec: float = 5) -> list[str]:
    from astroquery.ipac.ned import Ned
    t = Ned.query_region(SkyCoord(ra, dec, unit="deg"), radius=radius_arcsec * u.arcsec)
    return [str(x) for x in t["Object Name"]]


def vsx(ra: float, dec: float, radius_arcsec: float = 10) -> list[str]:
    from astroquery.vizier import Vizier

    def q(srv):
        v = Vizier(columns=["Name"], row_limit=50, vizier_server=srv)
        r = v.query_region(SkyCoord(ra, dec, unit="deg"), radius=radius_arcsec * u.arcsec, catalog="B/vsx/vsx")
        return [] if not r else [str(x) for x in r[0]["Name"]]
    return _with_mirrors(VIZIER_SERVERS, q)


def skybot(ra: float, dec: float, epoch_mjd: float, radius_arcsec: float = 30) -> list[str]:
    from astroquery.imcce import Skybot
    from astropy.time import Time
    try:
        t = Skybot.cone_search(SkyCoord(ra, dec, unit="deg"), radius_arcsec * u.arcsec,
                               Time(epoch_mjd, format="mjd"), location="500")
        return [str(x) for x in t["Name"]]
    except RuntimeError as e:  # astroquery raises when SkyBoT finds nothing
        if "No solar system object" in str(e):
            return []
        raise


SERVICES = {"simbad": simbad, "gaia": gaia, "ned": ned, "vsx": vsx}
_canary_ok: dict[str, bool] = {}


def canary(service: str) -> bool:
    if service not in _canary_ok:
        ra, dec, name = CANARIES[service]
        try:
            _canary_ok[service] = len(SERVICES[service](ra, dec, 10)) > 0
        except Exception:
            _canary_ok[service] = False
    return _canary_ok[service]


def check(ra: float, dec: float, services=("simbad", "gaia", "ned", "vsx"), radius_arcsec: float | None = None) -> list[dict]:
    """Return one log row per service: status in {match, no-match, error}."""
    rows = []
    for s in services:
        row = {"service": s, "ra": ra, "dec": dec, "queried_utc": _now(), "canary": CANARIES[s][2]}
        if not canary(s):
            rows.append({**row, "status": "error", "detail": "canary failed"})
            continue
        try:
            hits = SERVICES[s](ra, dec, radius_arcsec) if radius_arcsec else SERVICES[s](ra, dec)
            rows.append({**row, "status": "match" if hits else "no-match", "detail": "; ".join(hits[:5])})
        except Exception as e:  # a failed lookup is NOT a no-match
            rows.append({**row, "status": "error", "detail": repr(e)[:200]})
    return rows


if __name__ == "__main__":
    for s in SERVICES:
        print(s, "canary ok" if canary(s) else "CANARY FAILED")
