import pyvo
s=pyvo.dal.TAPService("https://gea.esac.esa.int/tap-server/tap")
q="""SELECT source_id,ra,dec,parallax,parallax_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,ruwe,astrometric_excess_noise,astrometric_excess_noise_sig,ipd_frac_multi_peak,ipd_gof_harmonic_amplitude,non_single_star,radial_velocity,radial_velocity_error,rv_amplitude_robust,teff_gspphot,logg_gspphot,distance_gspphot,phot_variable_flag,has_epoch_photometry,visibility_periods_used,pmra,pmdec,
DISTANCE(POINT(ra,dec),POINT(290.28489,51.03359))*3600 AS sep
FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(290.28489,51.03359,0.025)) ORDER BY sep"""
t=s.search(q).to_table().to_pandas()
import pandas as pd; pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
print(t.T.iloc[:, :3]); print(t[['source_id','sep','phot_g_mean_mag','bp_rp','parallax','ruwe']].to_string())
t.to_csv('data/gaia_neighbours.csv',index=False)
for tab in ['gaiadr3.vari_eclipsing_binary','gaiadr3.astrophysical_parameters','gaiadr3.nss_two_body_orbit','gaiadr3.vari_summary']:
  try:
    r=s.search(f"select * from {tab} where source_id={t.source_id[0]}").to_table().to_pandas(); print(tab, r.T if len(r) else 'none')
  except Exception as e: print(tab,e)
