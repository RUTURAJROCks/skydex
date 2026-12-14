import numpy as np,pandas as pd,sys; sys.path.insert(0,'code'); from common import *
tp=np.load('data/kepler_template.npz'); T=Template(tp['c'])
s=pd.read_csv('data/asassn_v.csv'); s['btjd']=hjdutc_to_btjd(s.hjd.values)
s['yr']=np.floor(2000+(s.btjd+2457000-2451544.5)/365.25).astype(int)
rows=[]
def go(lab,d,keep):
    y=10**(-0.4*(d.mag.values-d.mag.median())); t=d.btjd.values
    dt,e,_=bootstrap(t,y,T,nb=300,trend=False)
    _,chi,b,_=fit_shift(t,y,T,trend=False,grid=np.linspace(dt-0.005,dt+0.005,41))
    print(lab,len(t),round(np.median(t),1),round(dt*1440,2),round(e*1440,2),round(b[1],3))
    if keep: rows.append(dict(source='ASAS-SN',band='V',label=lab,btjd=np.median(t),n=len(t),dt_min=dt*1440,err_min=e*1440,amp_scale=b[1],dchi2_halfP=np.nan,note='ASAS-SN V (variable-star DB light curve), HJD_UTC->BJD_TDB'))
for yr,d in s.groupby('yr'):
    if len(d)>=30: go(str(yr),d,True)
go('2014-15',s[s.btjd<450],False); go('2016-18',s[s.btjd>=450],False)
lc=pd.read_csv('data/shifts_lc.csv'); lc=lc[lc.source!='ASAS-SN']; lc=pd.concat([lc,pd.DataFrame(rows)],ignore_index=True); lc.to_csv('data/shifts_lc.csv',index=False)
