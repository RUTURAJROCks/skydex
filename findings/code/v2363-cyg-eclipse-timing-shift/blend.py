# Pixel-level check using TESS-SPOC FFI target-pixel files, read into memory only (no FITS kept on disk).
import numpy as np,sys,pandas as pd,requests,io; sys.path.insert(0,'code')
from common import *
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord; import astropy.units as u
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
tp=np.load('data/kepler_template.npz'); T=Template(tp['c'])
g=pd.read_csv('data/gaia_neighbours.csv')
def pgram(tt,y,periods):
    base=np.var(y-np.polyval(np.polyfit(tt,y,1),tt)); out=[]
    for p in periods:
        ph=(tt/p)%1; X=np.column_stack([np.ones_like(tt),tt-tt.mean()]+[f(k*2*np.pi*ph) for k in (1,2,3,4) for f in (np.cos,np.sin)])
        r=y-X@np.linalg.lstsq(X,y,rcond=None)[0]; out.append(np.var(r))
    return 1-np.array(out)/base
res=[]; fig,axs=plt.subplots(2,3,figsize=(13,8))
for row,sec in enumerate([14,82]):
    u_='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/tess-spoc/s%04d/target/0000/0004/0695/1407/hlsp_tess-spoc_tess_phot_0000000406951407-s%04d_tess_v1_tp.fits'%(sec,sec)
    r=requests.get(u_,timeout=600); h=fits.open(io.BytesIO(r.content)); print(sec,r.status_code,len(r.content)//1e6,'MB')
    d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); q=np.array(d['QUALITY'])
    w=WCS(h[2].header); ap=h[2].data
    ok=(q==0)&np.isfinite(t)&np.all(np.isfinite(F.reshape(len(t),-1)),axis=1); t,F=t[ok],F[ok]
    ny,nx=F.shape[1:]; yy,xx=np.mgrid[:ny,:nx]
    x0,y0=[float(v) for v in w.world_to_pixel(CO)]
    med=np.median(F,axis=0)
    ph=phase(t); X=np.column_stack([np.ones_like(t),t-t.mean(),np.cos(4*np.pi*ph),np.sin(4*np.pi*ph)])
    amp=np.zeros((ny,nx)); pha=np.zeros((ny,nx))
    for i in range(ny):
        for j in range(nx):
            b=np.linalg.lstsq(X,F[:,i,j],rcond=None)[0]; amp[i,j]=np.hypot(b[2],b[3]); pha[i,j]=np.arctan2(b[3],b[2])
    frac=amp/np.clip(med,1,None)
    iy,ix=np.unravel_index(np.argmax(amp),amp.shape)
    s=(abs(xx-ix)<=1)&(abs(yy-iy)<=1)
    cm=((med*s*xx).sum()/(med*s).sum(),(med*s*yy).sum()/(med*s).sum()); ca=((amp*s*xx).sum()/(amp*s).sum(),(amp*s*yy).sum()/(amp*s).sum())
    # eclipse-phase consistency across bright pixels
    bright=amp>0.2*amp.max(); dph=np.degrees(np.angle(np.exp(1j*(pha[bright]-pha[iy,ix]))))
    print(f'S{sec} target pix ({x0:.2f},{y0:.2f}); max eclipse-amplitude pixel ({ix},{iy}); flux centroid {np.round(cm,2)}, amplitude centroid {np.round(ca,2)}; offset {np.hypot(cm[0]-ca[0],cm[1]-ca[1])*21:.1f} arcsec; 2f-phase spread over bright pixels {dph.std():.2f} deg')
    # target-centred single pixel and 3x3 light curves, and outer pixels
    tx,ty=int(round(x0)),int(round(y0))
    for name,m in [('1px',(xx==tx)&(yy==ty)),('3x3',(abs(xx-tx)<=1)&(abs(yy-ty)<=1)),('SPOC-ap',(ap&2)>0),('outer',np.hypot(xx-x0,yy-y0)>3.5)]:
        lc=(F*m).sum(axis=(1,2)); lc=lc/np.median(lc)
        pw=pgram(t,lc,np.linspace(0.15,3,4000)); pbest=np.linspace(0.15,3,4000)[np.argmax(pw)]
        fine=np.linspace(0.355,0.368,1301); pf=pgram(t,lc,fine)
        dt,_,bb,_=fit_shift(t,lc,T) if name!='outer' else (np.nan,0,[0,0],0)
        res.append(dict(sector=sec,aperture=name,npix=int(m.sum()),best_period=pbest,fine_best_period=fine[np.argmax(pf)],power_at_P0=pgram(t,lc,[P0])[0],power_best=pw.max(),shift_min=dt*1440,relative_amp=bb[1]))
        print(res[-1])
    px,py=w.world_to_pixel(SkyCoord(g.ra.values*u.deg,g.dec.values*u.deg))
    inside=(px>-0.5)&(px<nx-0.5)&(py>-0.5)&(py<ny-0.5)&(g.phot_g_mean_mag<18)
    print('Gaia G<18 sources in stamp:',inside.sum()); print(g[inside][['source_id','sep','phot_g_mean_mag']].to_string(index=False))
    for A,im,tt in zip(axs[row],[np.log10(np.clip(med,1,None)),amp,frac],['median flux (log)','2f eclipse amplitude','fractional amplitude']):
        A.imshow(im,origin='lower'); A.set_title(f'S{sec} {tt}'); A.plot(x0,y0,'r+',ms=14)
        A.scatter(px[inside],py[inside],s=25,facecolors='none',edgecolors='w')
plt.tight_layout(); plt.savefig('blend_pixels.png',dpi=85)
pd.DataFrame(res).to_csv('data/blend_results.csv',index=False)
