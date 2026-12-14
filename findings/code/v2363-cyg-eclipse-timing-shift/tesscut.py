# TESScut 11x11 for one sector (S40), analysed in memory; only reduced arrays are saved.
import requests,io,zipfile,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
u="https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=290.28489&dec=51.03359&y=11&x=11&sector=40"
r=requests.get(u,timeout=900); print(r.status_code,len(r.content))
z=zipfile.ZipFile(io.BytesIO(r.content)); n=z.namelist()[0]; print(n)
h=fits.open(io.BytesIO(z.read(n)))
d=h[1].data; t=np.array(d['TIME'],float); fl=np.array(d['FLUX'],float); q=np.array(d['QUALITY'])
w=WCS(h[2].header); print(h[1].header.get('TIMEREF'),h[1].header.get('TIMESYS'), fl.shape)
np.savez_compressed('data/tesscut_s40.npz',t=t,flux=fl,q=q,wcs=h[2].header.tostring())
