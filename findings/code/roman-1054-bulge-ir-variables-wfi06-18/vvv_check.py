"""VVV novelty check through ESO's public TAP (archive.eso.org/tap_cat): VIRAC2 sources, VVV variable list, bulge PSF photometry.
Canary = OGLE-BLG-ECL-098452 (star 4152). Appends rows to the known-check log. Usage: vvv_check.py candidates.csv log.csv"""
import sys, datetime as dt, warnings, numpy as np, pandas as pd, pyvo
warnings.filterwarnings("ignore")
tap = pyvo.dal.TAPService("http://archive.eso.org/tap_cat")
cols = {t: [r["column_name"] for r in tap.search(f"SELECT column_name FROM TAP_SCHEMA.columns WHERE table_name='{t}'")]
        for t in ["safcat.VVV_CAT_V2"]}
cat_cols = cols["safcat.VVV_CAT_V2"]
RA = next(c for c in cat_cols if c.upper() in ("RA2000", "RA")); DE = next(c for c in cat_cols if c.upper() in ("DEC2000", "DEC", "DE"))
R = 1.0 / 3600
Q = {
 "VIRAC2 (ESO VVVX_VIRAC_V2_SOURCES)": lambda ra, de: f"SELECT sourceid, ra, de, phot_ks_mean_mag, phot_ks_std_mag, phot_ks_n_epochs, ks_skew, ra AS xra, de AS xde FROM safcat.VVVX_VIRAC_V2_SOURCES WHERE CONTAINS(POINT('',ra,de),CIRCLE('',{ra},{de},{R}))=1",
 "VVV variable list (ESO VVV_VAR_V2)": lambda ra, de: f"SELECT v.IAUNAME, v.KSMEANMAG, v.KSAMPL, v.KSPROBVAR, c.{RA} AS xra, c.{DE} AS xde FROM safcat.VVV_VAR_V2 v JOIN safcat.VVV_CAT_V2 c ON v.SOURCEID=c.SOURCEID WHERE CONTAINS(POINT('',c.{RA},c.{DE}),CIRCLE('',{ra},{de},{R}))=1",
 "VVV bulge PSF photometry (ESO MW_BULGE_PSFPHOT_V1)": lambda ra, de: f"SELECT SOURCEID, J, K, RA2000 AS xra, DEC2000 AS xde FROM safcat.MW_BULGE_PSFPHOT_V1 WHERE CONTAINS(POINT('',RA2000,DEC2000),CIRCLE('',{ra},{de},{R}))=1",
}
c = pd.read_csv(sys.argv[1]); rows = []
for name, q in Q.items():
    for r in c.itertuples():
        row = dict(star=r.star, service=name, ra=r.ra, dec=r.dec, radius_arcsec=1.0, queried_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        try:
            t = tap.search(q(r.ra, r.dec)).to_table().to_pandas()
            t.columns = [x.lower() for x in t.columns]
            t["sep"] = np.hypot((t.xra - r.ra) * np.cos(np.radians(r.dec)), t.xde - r.dec) * 3600
            t = t.drop(columns=["xra", "xde"]).sort_values("sep")
            close = t[t.sep < 0.5]
            row.update(status="match" if len(close) else "no-match",
                       detail=(close.head(1).round(3).to_dict("records")[0].__str__() if len(close) else
                               (f"nearest at {t.sep.iloc[0]:.2f}\" (neighbour)" if len(t) else "nothing within 1\"")))
        except Exception as e:
            row.update(status="error", detail=repr(e)[:180])
        rows.append(row)
new = pd.DataFrame(rows)
canary = new[new.star.astype(str) == "4152"].set_index("service").status.to_dict()
new["canary"] = new.service.map(lambda s: "ok (star 4152 = OGLE-BLG-ECL-098452 matched)" if canary.get(s) == "match" else "CANARY FAILED: treat results as unverified")
print("canary:", canary)
print(new.pivot_table(index="star", columns="service", values="status", aggfunc="first").to_string())
for r in new[(new.status == "match") & (new.star.astype(str) != "4152")].itertuples(): print(r.star, "|", r.service, "|", r.detail)
log = pd.read_csv(sys.argv[2])
log = log[~log.service.str.startswith(("VIVA", "VIRAC (II/364)", "VVV DR4.2")) & ~log.service.str.contains("ESO")]
pd.concat([log, new]).to_csv(sys.argv[2], index=False)
