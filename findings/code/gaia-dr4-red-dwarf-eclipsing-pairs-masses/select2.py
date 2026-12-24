"""Sample A rebuilt. The Gaia numbers and positions printed in Oddo et al. table 1 do not belong to the TIC numbers of the same rows, so the stars are
identified by TIC number (periods checked by TIC against Liu et al. 2026), TIC position from MAST -> parent list of Gaia DR4 red dwarfs."""
from lib import *
import numpy as np
from astropy.coordinates import SkyCoord; import astropy.units as u
o = pd.read_csv(ROOT + "/data/cat/oddo.csv"); t = pd.read_csv(ROOT + "/data/cat/tic.csv", low_memory=False); p = pd.read_pickle(ROOT + "/data/cat/parent.pkl").reset_index(drop=True)
j = o.drop(columns=["ra", "dec"]).merge(t[["ID", "ra", "dec", "Tmag", "GAIAmag", "Jmag", "Hmag", "Kmag", "e_Kmag", "TWOMASS", "GAIA"]], left_on="tic", right_on="ID"); print("table Tmag against TIC Tmag of the same number: same", (abs(j.tmag - j.Tmag) < .03).sum(), "of", len(j))
j = j[["tic", "P", "T0", "d1", "d2", "ph2", "w1", "w2", "ecc", "r1", "r2", "m1", "m2", "ra", "dec", "Tmag", "GAIAmag", "Jmag", "Hmag", "Kmag", "e_Kmag", "GAIA"]].drop_duplicates("tic").rename(columns=dict(ra="ra00", dec="dec00"))
r00 = p.ra - p.pmra.fillna(0) * 16 / 3.6e6 / np.cos(np.radians(p.dec)); d00 = p.dec - p.pmdec.fillna(0) * 16 / 3.6e6
i, d, _ = SkyCoord(j.ra00.values * u.deg, j.dec00.values * u.deg).match_to_catalog_sky(SkyCoord(r00.values * u.deg, d00.values * u.deg)); d = d.arcsec; dg = np.abs(j.GAIAmag.values - p.phot_g_mean_mag.values[i]); ok = (d < 2) & ((dg < .3) | np.isnan(dg)); print("within 2 arcsec:", (d < 2).sum(), " with same G:", ok.sum())
m = pd.concat([j[ok].reset_index(drop=True), p.iloc[i[ok]].reset_index(drop=True)], axis=1); m["MG"] = m.phot_g_mean_mag + 5 * np.log10(m.parallax) - 10; m["MK"] = m.Kmag + 5 * np.log10(m.parallax) - 10
m = m[(m.parallax / m.parallax_error > 20) & ((m.rvs_spec_sig_to_noise >= 12) | m.rvs_spec_sig_to_noise.isna())].sort_values("rvs_spec_sig_to_noise", ascending=False); print("sample:", len(m), {c: int((m.rvs_spec_sig_to_noise >= c).sum()) for c in (15, 20, 25, 30, 40)}, "Gaia class", m.phot_variable_best_class.value_counts().to_dict())
ids = m.source_id.tolist(); L = lambda x: ",".join(map(str, x))
def ask(name, q):
    d = pd.concat([tap(q % L(ids[k:k+100]), timeout=90) for k in range(0, len(ids), 100)], ignore_index=True); d.to_csv(f"{ROOT}/data/cat/q2_{name}.csv", index=False); print(name, len(d), flush=True); return d
rv = ask("rvs", "SELECT source_id, rv_nb_transits AS ntr, nb_transits_total, rv_nb_deblended_transits, rv_amplitude_robust, rv_invalid_reason FROM gaiadr4.all_source_rvs WHERE source_id IN (%s)")
ve = ask("veb", "SELECT source_id, frequency, derived_primary_ecl_depth, derived_secondary_ecl_depth FROM gaiadr4.vari_eclipsing_binary WHERE source_id IN (%s)"); ns = ask("nss", "SELECT source_id, solution_type, period, eccentricity, semi_amplitude_primary, semi_amplitude_secondary FROM gaiadr4.nss_two_body_orbit WHERE source_id IN (%s)")
ask("nssmass", "SELECT source_id, m1, m2, combination_method FROM gaiadr4.nss_masses WHERE source_id IN (%s)")
m = m.merge(rv, on="source_id", how="left").merge(ve[["source_id", "frequency"]].drop_duplicates("source_id"), on="source_id", how="left"); m["Pgaia"] = 1 / m.frequency; x = m.P / m.Pgaia
print("Gaia DR4 periods:", x.notna().sum(), "same", (abs(x - 1) < .01).sum(), "half", (abs(x - .5) < .01).sum(), "double", (abs(x - 2) < .02).sum()); m.to_csv(ROOT + "/data/cat/sampleA2.csv", index=False)
g = ns.groupby("source_id").apply(lambda q: "; ".join("%s P%.4f K%.0f/%.0f" % (a, b, c, d) for a, b, c, d in zip(q.solution_type, q.period, q.semi_amplitude_primary, q.semi_amplitude_secondary)), include_groups=False).to_dict()
pd.set_option("display.width", 260)
print(m[["tic", "source_id", "phot_g_mean_mag", "bp_rp", "MG", "parallax", "rvs_spec_sig_to_noise", "ntr", "rv_nb_deblended_transits", "P", "Pgaia", "d1", "d2", "ph2", "ruwe", "phot_variable_best_class"]].head(45).round(3).assign(nss=lambda q: q.source_id.map(g)).to_string())
