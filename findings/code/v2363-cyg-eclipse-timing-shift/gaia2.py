import pyvo,pandas as pd
pd.set_option('display.max_rows',300)
s=pyvo.dal.TAPService("https://gea.esac.esa.int/tap-server/tap")
sid=2133175393951494272
for tab in ['gaiadr3.nss_acceleration_astro','gaiadr3.nss_non_linear_spectro','gaiadr3.nss_vim_fl']:
  try:
    r=s.search(f"select * from {tab} where source_id={sid}").to_table().to_pandas(); print(tab, r.T if len(r) else 'none')
  except Exception as e: print(tab,e)
r=s.search(f"select teff_gspphot,logg_gspphot,mh_gspphot,distance_gspphot,radius_flame,lum_flame,mass_flame,age_flame,teff_esphs,teff_gspspec,ag_gspphot,ebpminrp_gspphot,radius_gspphot,classlabel_espels from gaiadr3.astrophysical_parameters where source_id={sid}").to_table().to_pandas(); print(r.T)
r=s.search(f"select ruwe,astrometric_n_good_obs_al,astrometric_gof_al,astrometric_chi2_al,astrometric_params_solved,phot_bp_rp_excess_factor,rv_nb_transits,rv_chisq_pvalue,rv_renormalised_gof,ipd_frac_odd_win,duplicated_source from gaiadr3.gaia_source where source_id={sid}").to_table().to_pandas(); print(r.T)
