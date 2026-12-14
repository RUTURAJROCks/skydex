import numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
P0=0.361815; T0=-2046.346516   # reference ephemeris (BTJD), same as earlier review_harmonic.py
CO=SkyCoord(290.28489*u.deg,51.03359*u.deg)
GEO=EarthLocation.from_geocentric(0,0,0,unit=u.m)
NH=40
def hjdutc_to_btjd(hjd):
    """HJD(UTC) -> BJD_TDB-2457000. Geocentric observer (site term < 0.03 s)."""
    hjd=np.atleast_1d(np.asarray(hjd,float)); jd=hjd.copy()
    for _ in range(3):
        t=Time(jd,format='jd',scale='utc',location=GEO)
        lh=t.light_travel_time(CO,'heliocentric').to_value('day'); jd=hjd-lh
    t=Time(jd,format='jd',scale='utc',location=GEO)
    lb=t.light_travel_time(CO,'barycentric')
    return (t.tdb+lb).jd-2457000.0
def fourier_design(ph,nh=NH):
    w=2*np.pi*ph
    return np.column_stack([np.ones_like(ph)]+[f(k*w) for k in range(1,nh+1) for f in (np.cos,np.sin)])
class Template:
    def __init__(self,coef):
        self.c=coef; self.g=np.linspace(0,1,40001); self.v=fourier_design(self.g,len(coef)//2)@coef
    def __call__(self,ph): return np.interp(np.asarray(ph)%1,self.g,self.v)
def phase(t,dt=0.0): return ((t-T0-dt)/P0)%1
def fit_shift(t,y,tmpl,w=None,trend=True,grid=None,window=None):
    """min chi2 over dt of y = a + b*T(phase(t-dt)) [+ c*(t-tm)]. returns dt (days), chi2, coefs."""
    if w is None: w=np.ones_like(y)
    if grid is None: grid=np.linspace(-0.25*P0,0.25*P0,1001)
    tm=np.mean(t)
    def chi(dt):
        ph=phase(t,dt); m=tmpl(ph)
        X=[np.ones_like(t),m]+([t-tm] if trend else [])
        X=np.column_stack(X)
        sel=np.ones(len(t),bool) if window is None else window(ph)
        sw=np.sqrt(w[sel]); b=np.linalg.lstsq(X[sel]*sw[:,None],y[sel]*sw,rcond=None)[0]
        r=(y[sel]-X[sel]@b); return np.sum(w[sel]*r*r),b
    c=np.array([chi(g)[0] for g in grid]); i=np.argmin(c)
    # refine
    lo,hi=grid[max(i-2,0)],grid[min(i+2,len(grid)-1)]
    fine=np.linspace(lo,hi,201); cf=np.array([chi(g)[0] for g in fine]); j=np.argmin(cf)
    k=slice(max(j-15,0),min(j+16,len(fine)))
    a2,a1,a0=np.polyfit(fine[k],cf[k],2); dt=-a1/(2*a2) if a2>0 else fine[j]
    c2,b=chi(dt); return dt,c2,b,(grid,c)
def bootstrap(t,y,tmpl,nb=200,seed=1,**kw):
    rng=np.random.default_rng(seed); dt0,_,b,_=fit_shift(t,y,tmpl,**kw)
    g=np.linspace(dt0-0.03,dt0+0.03,121)
    out=[]
    for _ in range(nb):
        i=rng.integers(0,len(t),len(t))
        out.append(fit_shift(t[i],y[i],tmpl,grid=g,**kw)[0])
    out=np.array(out); return dt0, 0.5*(np.percentile(out,84)-np.percentile(out,16)), out
