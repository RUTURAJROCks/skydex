import pyvo,pandas as pd
pd.set_option('display.max_rows',400); pd.set_option('display.width',200)
s=pyvo.dal.TAPService("https://gea.esac.esa.int/tap-server/tap")
q=lambda x: s.search(x).to_table().to_pandas()
n=q("select * from gaiadr4.dr3_neighbourhood where dr3_source_id=2133175393951494272"); print(n.T)
sid=int(n.sort_values('angular_distance').iloc[0]['source_id'])
print('DR4 id',sid)
g=q(f"select * from gaiadr4.gaia_source where source_id={sid}"); print(g.T.to_string())
g.to_csv('data/gaiadr4_source.csv',index=False)
for tab in ['nss_two_body_orbit','nss_acceleration_astro','nss_non_linear_spectro','nss_vim_fl','nss_multiplicity','nss_multiple_orbits','nss_resolved_pair','resolved_pair_orbit','vari_eclipsing_binary','rv_combined_orbital_solutions','rvs_two_body_orbit','vari_summary','all_source_flags','gaia_source_environment']:
    try:
        r=q(f"select * from gaiadr4.{tab} where source_id={sid}"); print('==',tab,len(r)); 
        if len(r): print(r.T.to_string()); r.to_csv(f'data/gaiadr4_{tab}.csv',index=False)
    except Exception as e: print('==',tab,'ERR',str(e)[:150])
# neighbours within 20 arcsec in DR4
nb=q("select source_id,ra,dec,phot_g_mean_mag,DISTANCE(POINT(ra,dec),POINT(290.28489,51.03359))*3600 as sep from gaiadr4.gaia_source where 1=CONTAINS(POINT(ra,dec),CIRCLE(290.28489,51.03359,0.006)) order by sep"); print(nb)
