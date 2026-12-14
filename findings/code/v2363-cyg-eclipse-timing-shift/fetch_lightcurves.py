"""Fetch the public Kepler and TESS-SPOC light curves of KIC 12305537 = TIC 406951407 into cache/ktime/.
Kepler: Villanova Kepler EB archive (long cadence, detrended flux). TESS: SPOC 2-min light curves from MAST.
QLP sectors 15, 74, 75 come from get_qlp.py; TESS cutouts for the blend test from tesscut.py."""
import io, re, requests, numpy as np
from pathlib import Path
from astropy.io import fits
KIC, TIC = 12305537, 406951407
c = Path('cache/ktime'); c.mkdir(parents=True, exist_ok=True)
r = requests.get('https://keplerebs.villanova.edu/data/', params={'k': f'{KIC}.00', 'cadence': 'lc', 'data': 'data'}, timeout=90)
r.raise_for_status(); assert r.content.startswith(b'# bjd')
a = np.loadtxt(io.BytesIO(r.content))
np.savez_compressed(c / f'{KIC}.npz', t=a[:, 0] - 57000, f=a[:, 6], raw=a[:, 2])  # BTJD
for sector in (14, 53, 54, 55, 56, 76, 80, 81, 82, 83):
    n = f'{TIC:016d}'
    url = f'https://archive.stsci.edu/missions/tess/tid/s{sector:04d}/' + '/'.join(n[i:i+4] for i in range(0, 16, 4)) + '/'
    d = requests.get(url, timeout=30)
    if d.status_code == 404: print(sector, 'no SPOC light curve'); continue
    link = re.findall(r'href="(tess[0-9a-z-]+_lc.fits)"', d.text)[0]
    with fits.open(io.BytesIO(requests.get(url + link, timeout=120).content)) as h:
        assert h[0].header['TICID'] == TIC and h[0].header['SECTOR'] == sector
        x = h[1].data
        np.savez_compressed(c / f'{KIC}-{sector}.npz', t=x['TIME'].astype(float), f=x['PDCSAP_FLUX'].astype(float),
                            raw=x['SAP_FLUX'].astype(float), q=x['QUALITY'].astype(int), url=url + link)
    print(sector, 'ok')
