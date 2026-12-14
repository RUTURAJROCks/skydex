# Times of minimum implied by Gaia DR3/DR4 eclipsing-binary geometric models (auxiliary only).
import numpy as np,sys; sys.path.insert(0,'code'); from common import *
tp=np.load('data/kepler_template.npz'); mp=tp['minph']
# TCB -> TDB: TDB = TCB - L_B*(JD_TCB - 2443144.5003725)*86400 s
LB=1.550519768e-8
out=[]
for rel,ref,f,phs in [('DR3',2238.142948,2.763797,[0.211622,0.729859]),('DR4',2709.763408,2.763798,[0.748776,0.25798])]:
    for ph in phs:
        jd_tcb=2455197.5+ref+ph/f
        jd_tdb=jd_tcb-LB*(jd_tcb-2443144.5003725)
        bt=jd_tdb-2457000
        # O-C against reference ephemeris, comparing to nearest template minimum (mod P/2)
        best=None
        for m in mp:
            E=np.round((bt-T0-m*P0)/P0); oc=(bt-(T0+(E+m)*P0))*1440
            if best is None or abs(oc)<abs(best): best=oc
        out.append((rel,ph,bt,best)); print(rel,ph,'BTJD',round(bt,5),'O-C min',round(best,2),' TCB-TDB s',round((jd_tcb-jd_tdb)*86400,1))
