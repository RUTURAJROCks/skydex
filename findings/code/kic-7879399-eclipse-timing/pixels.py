"""Compare in-eclipse and shoulder images. Fetch the public SPOC target pixels."""
from pathlib import Path
from astropy.io import fits
import io, requests, numpy as np, pandas as pd
o=Path(__file__).parent
def stamp(sec):
    url=pd.read_csv(o/'inputs.csv').set_index('sector').loc[sec,'url'].replace('_lc.fits','_tp.fits')
    r=requests.get(url,timeout=300)
    r.raise_for_status()
    with fits.open(io.BytesIO(r.content)) as h:
        assert h[0].header['TICID']==158389967 and h[0].header['SECTOR']==sec
        d=h[1].data
        ix=(d['QUALITY']==0)&np.isfinite(d['TIME'])
        return dict(t=d['TIME'][ix],flux=d['FLUX'][ix],mask=h[2].data)
def check(sec,a):
    row=pd.read_csv(o/'lead.csv').set_index('sector').loc[sec]
    aperture=(a['mask']&2)!=0
    for j,lag in [(0,row.primary),(.5,row.secondary)]:
        z=(a['t']+1924.180535)/.392697-j-lag/(1440*.392697)
        phase=abs((z+.5)%1-.5)
        for ix in np.array_split(np.arange(len(z)),2):
            core=ix[phase[ix]<.025]
            outer=ix[(phase[ix]>.17)&(phase[ix]<.23)]
            diff=np.nanmedian(a['flux'][outer],0)-np.nanmedian(a['flux'][core],0)
            diff-=np.nanmedian(diff[~aperture])
            y,x=np.unravel_index(np.nanargmax(diff),diff.shape)
            print(sec,j,len(core),len(outer),x,y,aperture[y,x],np.nansum(diff[aperture]).round(2))
if __name__=='__main__':
    for sec in (14,82):check(sec,stamp(sec))
