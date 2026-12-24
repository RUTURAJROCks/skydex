"""Recompute the numbers in the entry from the CSV files beside this script. No network. Needs numpy, pandas."""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); r=pd.read_csv(os.path.join(H,'radio.csv')).set_index('survey'); c=pd.read_csv(os.path.join(H,'crts_nightly.csv')); o=pd.read_csv(os.path.join(H,'vlass_offsets.csv'))
S,E,N=r.flux_mjy,r.err_mjy,r.freq_ghz
def al(a,b): return np.log(S[b]/S[a])/np.log(N[b]/N[a]),np.hypot(E[a]/S[a],E[b]/S[b])/abs(np.log(N[b]/N[a]))
P=[('RACS-low1','VLASS1'),('RACS-mid1','VLASS2'),('RACS-low3','VLASS3')]; A=[al(*p) for p in P]
for p,a in zip(P,A): print('spectral index',*p,'%.2f +/- %.2f'%a)
UL=max(S.FIRST,0)+3*E.FIRST+.25; k=(1.4/3)**max(a+2*e for a,e in A); LOSS=1.25/2.33; CL=UL/LOSS; print('FIRST 3 sd limit %.2f mJy; cautious limit, if FIRST lost flux as for the neighbour 6 arcmin away (1.25 of 2.33 mJy), %.2f'%(UL,CL))
for v in ('VLASS1','VLASS2','VLASS3'): print('R1',v,'at 1.4 GHz %.2f mJy, %.1f times the formal and %.1f times the cautious limit'%(S[v]*k,S[v]*k/UL,S[v]*k/CL))
print('RACS-mid over the limit: formal %.1f, cautious %.1f'%(S['RACS-mid1']/UL,S['RACS-mid1']/CL)); print('R3 RACS-mid minus NVSS: %.1f sd'%((S['RACS-mid1']-S.NVSS)/np.hypot(E['RACS-mid1'],E.NVSS)))
w=1/o.stat_err**2; e,n=(o.east*w).sum()/w.sum(),(o.north*w).sum()/w.sum(); print('R4 mean VLASS offset from Gaia nucleus %.2f arcsec = %.0f pc (statistical %.2f per axis)'%(np.hypot(e,n),np.hypot(e,n)*594,w.sum()**-.5))
a_,b_=S.VLASS1,S.VLASS3
for lab,cor in (('as measured',1.),('corrected for two compact neighbours that dropped 14%',.86)): y=b_/cor; e_=np.sqrt(E.VLASS1**2+(E.VLASS3/cor)**2+(.1*a_)**2+(.1*y)**2); print('VLASS 1 to 3, %s: %.0f%%, %.1f sd with 10%% calibration error per epoch'%(lab,100*(y/a_-1),(a_-y)/e_))
print('144 to 888 MHz spectral index, both 2022: peak %+.1f, total %+.1f'%tuple(np.log(S['RACS-low2']/S[q_])/np.log(N['RACS-low2']/.144) for q_ in ('LoTSS DR3 peak','LoTSS DR3 total')))
DL=130.1*3.0857e24; print('L(3 GHz, 2019) %.1e erg/s/Hz'%(4*np.pi*DL**2*S.VLASS1*1e-26)); print('star formation from WISE 22 um (7.3 mJy): %.1f to %.1f mJy at 1.4 GHz'%(7.3/10**1.3,7.3/10))
q=c[(c.night<55710)]; b=np.average(q.mag,weights=q.n); sd=q[q.n>=3].mag.std(); print('CRTS baseline %.3f, nightly scatter %.3f'%(b,sd)); x=c[(c.night>55710)&(c.night<56070)]; f=10**(-.4*x.mag)-10**(-.4*b)
for t,mag,fl in zip(x.night,x.mag,f): print('  MJD',t,'galaxy %.2f, outburst alone %.2f, M %.1f'%(mag,-2.5*np.log10(fl) if fl>0 else np.nan,(-2.5*np.log10(fl) if fl>0 else np.nan)-35.57))
y=x[(f>0)&(x.night<55950)]; p=np.polyfit(y.night,np.log(f[y.index]),1); print('e-folding time %.0f days'%(-1/p[0])); print('nights after MJD 56070 brighter than baseline by > 0.15 mag:',int(((c.night>56070)&(c.mag<b-.15)&(c.n>=3)).sum()),'; before MJD 55710:',int(((c.night<55710)&(c.mag<b-.15)&(c.n>=3)).sum()))
