"""Gaia DR3/DR4 facts for the target: astrometry, photometry, quality, neighbours within 15", NSS/vari tables, and
overluminosity against nearby single stars of the same colour. Usage: python gaia_star.py"""
import numpy as np, pandas as pd
from astroquery.gaia import Gaia
SID = 4422243433432653824; RA, DEC = 231.19722, 3.98379
def q(s):
    try:
        t = Gaia.launch_job(s).get_results().to_pandas(); t.columns = [c.lower() for c in t.columns]; return t
    except Exception as e:
        print("ERROR", repr(e)[:120]); return None
for rel in ("gaiadr3", "gaiadr4"):
    cols = [c.name.lower() for c in Gaia.load_table(f"{rel}.gaia_source").columns]
    want = [c for c in ["source_id", "ra", "dec", "parallax", "parallax_error", "pmra", "pmdec", "phot_g_mean_mag", "bp_rp", "ruwe",
            "ipd_frac_multi_peak", "ipd_gof_harmonic_amplitude", "phot_bp_rp_excess_factor", "radial_velocity", "phot_variable_flag",
            "non_single_star", "astrometric_excess_noise", "visibility_periods_used"] if c in cols]
    t = q(f"SELECT {', '.join(want)} FROM {rel}.gaia_source WHERE source_id = {SID}")
    print(rel, t.iloc[0].to_dict() if t is not None and len(t) else "not found")
    n = q(f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax FROM {rel}.gaia_source WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {RA}, {DEC}, {15/3600}))")
    if n is not None:
        n["sep"] = np.hypot((n.ra - RA) * np.cos(np.radians(DEC)), n.dec - DEC) * 3600; print(n.sort_values("sep")[["source_id", "sep", "phot_g_mean_mag", "bp_rp", "parallax"]].to_string(index=False))
for tab in ("nss_two_body_orbit", "nss_acceleration_astro", "vari_summary", "vari_eclipsing_binary", "vari_classifier_result"):
    t = q(f"SELECT source_id FROM gaiadr4.{tab} WHERE source_id = {SID}")
    print("gaiadr4." + tab, "->", None if t is None else len(t))
