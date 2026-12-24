"""Gaia DR4 mean low-resolution spectra (gaia_spectra.csv, scaled): does the published or the other redshift fit better?
Model: Selsing et al. (2016) quasar composite smoothed to Gaia's resolution times a cubic polynomial. Needs numpy and pandas, no network.
Controls: quasars whose published Mg II redshift is right; the other redshift is what C IV would give."""
import pathlib, numpy as np, pandas as pd
H=pathlib.Path(__file__).parent; T=pd.read_csv(H/'selsing2016.csv').values
def chi(w,f,e,z):
    l=T[:,0]*(1+z); m=np.full(len(w),np.nan)
    for i,x in enumerate(w):
        s=35*x/5000 if x<6500 else 60*x/8000; k=np.exp(-.5*((l-x)/s)**2)
        if k.sum()>1e-6: m[i]=(k*T[:,1]).sum()/k.sum()
    ok=np.isfinite(m)&(w>1100*(1+z)); q=np.linspace(-1,1,len(w)); s=np.hypot(e,.02*np.abs(f)); A=(m[:,None]*q[:,None]**np.arange(4))[ok]/s[ok][:,None]; b=(f/s)[ok]
    c,*_=np.linalg.lstsq(A,b,rcond=None); return ((b-A@c)**2).sum()/ok.sum()
if __name__=='__main__':
    S=dict(list(pd.read_csv(H/'gaia_spectra.csv').groupby('targetname'))); t=pd.read_csv(H/'gaia_test_input.csv',dtype={'gaia_dr4_id':str}); R=[]
    for x in t.itertuples(): d=S[x.targetname]; a=(d.wave.values.astype(float),d.flux.values,d.err.values); R.append((x.targetname,x.kind,round(chi(*a,x.z_published),2),round(chi(*a,x.z_test),2)))
    r=pd.DataFrame(R,columns=['targetname','kind','chi2_published','chi2_other']); r['other_better']=r.chi2_other<r.chi2_published; print(r.to_string()); print(r.groupby('kind').other_better.agg(['sum','size']))
