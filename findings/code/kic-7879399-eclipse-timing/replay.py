"""Python 3.12. Run in a disposable copy to regenerate tables and figure."""
import io, subprocess, sys
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from astropy.io import fits

root = Path(__file__).resolve().parent
inputs = root / 'inputs'
inputs.mkdir(exist_ok=True)
for r in pd.read_csv(root / 'inputs.csv').itertuples():
    name = '7879399' + (f'-{r.sector}' if r.sector else '')
    dest = inputs / (name + '.npz')
    if not dest.exists():
        response = requests.get(r.url, timeout=150)
        response.raise_for_status()
        if r.sector:
            with fits.open(io.BytesIO(response.content)) as hdus:
                assert hdus[0].header['TICID'] == 158389967
                assert hdus[0].header['SECTOR'] == r.sector
                a = hdus[1].data
                np.savez_compressed(dest,t=a['TIME'].astype(float),f=a['PDCSAP_FLUX'].astype(float),
                                    raw=a['SAP_FLUX'].astype(float),q=a['QUALITY'].astype(int))
        else:
            a = np.loadtxt(io.BytesIO(response.content))
            np.savez_compressed(dest,t=a[:,0]-57000,f=a[:,6],raw=a[:,2])
    assert len(np.load(dest)['t']) == r.rows
assert len(list(inputs.glob('7879399*.npz'))) == 10
for script in ['scan','check','plot','individual']:
    subprocess.run([sys.executable,str(root / (script+'.py'))],check=True)
lead = pd.read_csv(root/'lead.csv').sort_values('btjd')
assert len(lead)==9
np.testing.assert_allclose(lead.mid_res.values[[0,-1]],[16.0745,36.252],atol=.02)
assert pd.read_csv(root/'events.csv').groupby('eclipse').size().to_dict()=={'primary':554,'secondary':557}
# Post hoc order check. Permute whole sector means, never individual samples.
from itertools import permutations
values = lead.mid_res.tolist()
ordered = sum(all(x < y for x,y in zip(row,row[1:])) for row in permutations(values))
print('Strictly increasing orders among all 9! permutations',ordered)
assert ordered == 1 and values == sorted(values)
