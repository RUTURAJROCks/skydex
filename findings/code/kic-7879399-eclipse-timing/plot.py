from pathlib import Path
import pandas as pd,numpy as np,matplotlib.pyplot as plt
from astropy.time import Time
o=Path(__file__).parent
a=pd.read_csv(o/'fits.csv').query('kic==7879399').sort_values('btjd')
b=pd.read_csv(o/'phase.csv').query('kic==7879399 and sector>0').sort_values('btjd')
s=a[a.sector>0].copy()
s['h2']=b[b.flux=='f'].h2all.values;s['raw']=b[b.flux=='raw'].h2all.values
for v in ['mid_res','h2','raw']:
 s[v+'_curve']=s[v]-np.interp(s.btjd,s.btjd.values[[0,-1]],s[v].values[[0,-1]])
print(s[['sector','pd','sd','mid_res','h2','raw','mid_res_curve','h2_curve']].round(3).to_string(index=False));print(s[['pd','sd']].sum(),abs(s.h2-s.raw).max())
s.to_csv(o/'lead.csv',index=False)
yr=lambda x:Time(x.values+2457000,format='jd',scale='tdb').decimalyear
plt.style.use('dark_background')
fig,(ax,az)=plt.subplots(1,2,figsize=(11.5,4.5),gridspec_kw={'width_ratios':[1.45,1]})
fig.patch.set_facecolor('#0c1929')
for p in [ax,az]:
 p.set_facecolor('#0c1929');p.spines[['right','top']].set_visible(False)
 p.grid(axis='y',color='#2c4055');p.set_axisbelow(True);p.tick_params(colors='#c0d0dc',labelsize=9)
 p.axhline(0,color='#7d97a7',lw=.8,ls='--')
k=a[a.sector==0]
ax.scatter(yr(k.btjd),k.mid_res,label='Kepler',c='#92b4ff',s=22)
ax.scatter(yr(s.btjd),s.mid_res,label='TESS',c='#58e2bf',s=28)
ax.set_title('Delay from the Kepler prediction',loc='left',fontsize=12)
ax.set_ylabel('Minutes');ax.set_xticks([2010,2013,2016,2019,2022,2025])
ax.legend(loc='upper left',frameon=False)
ax.text(2014.4,6,'No observations used',color='#8ba3bd',fontsize=9)
az.scatter(yr(s.btjd),s.mid_res_curve,c='#58e2bf',label='Mean eclipse timing',s=33)
az.scatter(yr(s.btjd),s.h2_curve,c='#ffc486',label='Harmonic fit',marker='+',s=58)
az.set_title('TESS deviation from a straight line',loc='left',fontsize=12)
az.set_ylabel('Minutes');az.set_ylim(-3.7,.5);az.set_xticks(range(2019,2026))
az.legend(frameon=False,loc='lower left',fontsize=9)
fig.text(.058,.923,'KIC 7879399    /    Both eclipses arrive progressively later',size=16,weight='bold')
fig.text(.058,.04,'The green points average both eclipse delays. Each series on the right uses its own line through the first and last TESS points.',color='#bfd2e0',size=9)
fig.subplots_adjust(left=.066,right=.98,bottom=.17,top=.79,wspace=.22)
fig.savefig(o/'timing.webp',dpi=105)
