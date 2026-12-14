import requests,io
from astropy.io.votable import parse
import numpy as np,pandas as pd
u="https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR3+2133175393951494272&FORMAT=votable&RELEASE=Gaia+DR3&DATA_STRUCTURE=INDIVIDUAL"
r=requests.get(u,timeout=300); print(r.status_code,len(r.content),r.headers.get('content-type'))
import zipfile
z=zipfile.ZipFile(io.BytesIO(r.content)); print(z.namelist())
for n in z.namelist():
  t=parse(io.BytesIO(z.read(n))).get_first_table().to_table().to_pandas()
  print(t.columns.tolist(), len(t)); print(t.head())
  t.to_csv('data/gaia_epoch.csv',index=False)
