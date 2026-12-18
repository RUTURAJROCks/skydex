"""Gaia DR4 check for the WFI06-18 candidates (adapted from scripts/gaia_dr4_check.py, which read WFI02-05): nearest DR4
source within 1", its phot_variable_flag, and any row in gaiadr4.vari_summary / vari_classifier_result /
vari_eclipsing_binary. Canary (kept from the WFI02-05 script): WFI02 1527 = Gaia DR3/DR4 4057471448666696320, a known Gaia
eclipsing binary; it is appended to the query list and must come back matched and VARIABLE, or every no-match is an error.
Usage: python scripts/gaia_dr4_check_wfi06_18.py -> data/gaia_dr4_check_wfi06-18.csv"""
import datetime, numpy as np, pandas as pd
from astroquery.gaia import Gaia
K = pd.read_csv("data/candidates_1054_wfi06-18.csv", dtype={"det": str})[["det", "star", "ra", "dec", "verdict"]]
K = pd.concat([K, pd.DataFrame([dict(det="02", star="02-1527", ra=266.6930558, dec=-29.0509691, verdict="canary")])])
cols = [c.name.lower() for c in Gaia.load_table("gaiadr4.gaia_source").columns]
want = [c for c in ("source_id", "ra", "dec", "phot_g_mean_mag", "phot_variable_flag") if c in cols]
print("DR4 gaia_source has phot_variable_flag:", "phot_variable_flag" in cols)
rows = []
for r in K.itertuples():
    q = (f"SELECT {', '.join(want)} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {r.ra}, {r.dec}, {1/3600}))")
    err = ""
    for attempt in range(3):
        try:
            G = Gaia.launch_job(q).get_results().to_pandas(); G.columns = [c.lower() for c in G.columns]; err = ""; break
        except Exception as e:
            G = pd.DataFrame(); err = repr(e)[:80]
    if len(G):
        G["sep"] = np.hypot((G.ra - r.ra) * np.cos(np.radians(r.dec)), G.dec - r.dec) * 3600; g = G.sort_values("sep").iloc[0]
        rows.append(dict(det=r.det, star=r.star, verdict=r.verdict, dr4_source_id=int(g.source_id), sep=round(float(g.sep), 3),
                         n_within1=len(G), g=float(g.get("phot_g_mean_mag", np.nan)), var_flag=str(g.get("phot_variable_flag", "")), status="match"))
    else:
        rows.append(dict(det=r.det, star=r.star, verdict=r.verdict, dr4_source_id=None, status="error: " + err if err else "no-match"))
R = pd.DataFrame(rows)
# keep source_id as exact Int64: a float column (None mixed in) rounds 19-digit ids to the nearest 512 and the vari_* lookups
# then query the wrong ids (bug present in scripts/gaia_dr4_check.py, found 2026-12-14)
R["dr4_source_id"] = pd.Series([r["dr4_source_id"] for r in rows], dtype="Int64"); ids = [int(x) for x in R.dr4_source_id.dropna()]
for tab in ("vari_summary", "vari_classifier_result", "vari_eclipsing_binary"):
    sel = "source_id, best_class_name" if tab == "vari_classifier_result" else "source_id"
    t = None
    for attempt in range(3):
        try:
            t = Gaia.launch_job_async(f"SELECT {sel} FROM gaiadr4.{tab} WHERE source_id IN ({','.join(map(str, ids))})").get_results().to_pandas(); break
        except Exception as e:
            print(tab, "ERROR", repr(e)[:100])
            if sel != "source_id": sel = "source_id"   # retry without the class column
    if t is None: R[tab] = "error"; continue
    t.columns = [c.lower() for c in t.columns]
    R[tab] = R.dr4_source_id.isin(t.source_id) if len(t) else False
    if len(t) and "best_class_name" in t: R = R.merge(t[["source_id", "best_class_name"]].rename(columns={"source_id": "dr4_source_id"}), on="dr4_source_id", how="left")
R["queried_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
can = R[R.star == "02-1527"].iloc[0]
ok = can.status == "match" and can.var_flag == "VARIABLE"
print("canary 02-1527:", can.to_dict(), "->", "OK" if ok else "FAILED")
R["canary"] = "ok (02-1527 matched, VARIABLE)" if ok else "CANARY FAILED: no-match rows are errors"
if not ok: R.loc[R.status == "no-match", "status"] = "error: canary failed"
R.to_csv("data/gaia_dr4_check_wfi06-18.csv", index=False)
print("DR4 counterpart within 1\":", R.dr4_source_id.notna().sum(), "of", len(R), "| status:", R.status.value_counts().to_dict())
fl = [c for c in ("vari_summary", "vari_classifier_result", "vari_eclipsing_binary") if R[c].dtype == bool]
print(R[R[fl].any(axis=1) | R.var_flag.eq("VARIABLE")].to_string(index=False))
