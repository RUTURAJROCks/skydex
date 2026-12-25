"""Measured 5-sigma depth of the SkyMapper images of 2018-04-30 at ASKAP J1448-6856. 
Reads the fluxes measured on those images (data/smss_20180430_fluxes.csv), no network. To measure again, download the SkyMapper DR4 cutouts of
images 20180430142229-32 (g), 20180430142300-32 (r) and 20180430142326-32 (i) around 222.14223 -68.94544 and pass the three files."""
import numpy as np,pandas as pd,os,sys,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.stats import sigma_clipped_stats as scs
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data',''); ra,de=222.14223,-68.94544; M=pd.read_csv(D+'smss_field_stars.csv')
def flux(im,x,y,s):
    x0,y0=int(round(x)),int(round(y)); h=int(4*s)+4
    if x0-h<0 or y0-h<0 or x0+h>=im.shape[1] or y0+h>=im.shape[0]: return np.nan
    Y,X=np.mgrid[y0-h:y0+h+1,x0-h:x0+h+1]; c=im[y0-h:y0+h+1,x0-h:x0+h+1]; rr=np.hypot(X-x,Y-y); b=np.nanmedian(c[rr>3.2*s]); g=np.exp(-rr**2/2/s/s)/(2*np.pi*s*s); m=rr<2.2*s
    return np.nansum(g[m]*(c[m]-b))/np.nansum(g[m]**2)
def measure(b,fw,h):
    """Raw fluxes from one downloaded image: comparison stars, 300 star-free places, the target."""
    im=h.data.astype(float); w=WCS(h.header); s=fw/2.3548/.497; R=[]
    q=M[M[b].between(14.5,17.5)]
    for (x,y),m in zip(w.all_world2pix(q[['ra','dec']].values,0),q[b]): R.append((b,'star',m,flux(im,x,y,s)))
    A=w.all_world2pix(M[['ra','dec']].values,0); k=0
    while k<300:
        p=rng.uniform(12,np.array(im.shape[::-1])-12)
        if np.hypot(*(A-p).T).min()>3*s: R.append((b,'sky',np.nan,flux(im,*p,s))); k+=1
    R.append((b,'target',np.nan,flux(im,*w.all_world2pix([[ra,de]],0)[0],s))); return R
BANDS=(('g',4.10,5),('r',3.54,5),('i',3.01,10))
if len(sys.argv)==4:   # python3 depth.py g.fits r.fits i.fits : measure again from the SkyMapper DR4 images
    rng=np.random.default_rng(4); R=[]
    for (b,fw,t),f in zip(BANDS,sys.argv[1:]): R+=measure(b,fw,fits.open(f)[0])
    pd.DataFrame(R,columns=['band','kind','catalogue_mag','flux']).to_csv(D+'smss_20180430_fluxes.csv',index=False)
T=pd.read_csv(D+'smss_20180430_fluxes.csv')
for b,fw,t in BANDS:
    q=T[T.band==b]; c=q[(q.kind=='star')&(q.flux>0)]; zp=scs(c.catalogue_mag.values+2.5*np.log10(c.flux.values),sigma=2.5)
    B=q[q.kind=='sky'].flux.dropna().values; sg=1.4826*np.median(abs(B-np.median(B))); ft=q[q.kind=='target'].flux.values[0]-np.median(B)
    f=lambda m:10**(-.4*(m-zp[1]))/sg
    print(f'{b}: {t} s exposure, {len(c)} comparison stars, 5-sigma limit {zp[1]-2.5*np.log10(5*sg):.2f}, target S/N {ft/sg:.1f}, S/N expected for a 19.2 mag star {f(19.2):.1f}')
