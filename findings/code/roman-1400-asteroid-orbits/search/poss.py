"""Could an unmatched track be a catalogued asteroid whose orbit is poorly known? Slide every catalogued body with U>=2 along its own orbit and look for the same place AND motion."""
import numpy as np,pandas as pd
from roman_agent import orbits as O
def osc(r,v):
    """State (ICRS axes) -> elements dict arrays."""
    ro=lambda u:np.stack([u[:,0],u[:,1]*np.cos(O.EPS)+u[:,2]*np.sin(O.EPS),-u[:,1]*np.sin(O.EPS)+u[:,2]*np.cos(O.EPS)],1);r,v=ro(r),ro(v);K2=O.K**2;R=np.linalg.norm(r,axis=1);h=np.cross(r,v);H=np.linalg.norm(h,axis=1);ev=np.cross(v,h)/K2-r/R[:,None];e=np.linalg.norm(ev,axis=1);a=1/(2/R-(v*v).sum(1)/K2)
    i=np.degrees(np.arccos(h[:,2]/H));om=np.degrees(np.arctan2(h[:,0],-h[:,1]))%360;n=np.stack([-h[:,1],h[:,0],0*H],1);w=np.degrees(np.arccos(np.clip((n*ev).sum(1)/np.linalg.norm(n,axis=1)/e,-1,1)));w=np.where(ev[:,2]>=0,w,360-w)
    nu=np.degrees(np.arccos(np.clip((ev*r).sum(1)/e/R,-1,1)));nu=np.where((r*v).sum(1)>=0,nu,360-nu);E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(np.radians(nu)/2));return dict(a=a,e=e,i=i,om=om,w=w,ma=np.degrees(E-e*np.sin(E))%360)
def slide(near,t,obs,dM):
    """Place, motion of each body with its mean anomaly shifted by dM (deg grid). Returns ra,dec,vE,vN arrays [body, shift] and distance."""
    T=O.Track(near,t-1,t+1);n=len(near);S=np.zeros((n,6))
    for i,m,s in T.sol: y=s(t+O.TT);S[i,:3]=y[:3*m].reshape(m,3);S[i,3:]=y[3*m:].reshape(m,3)
    el=osc(S[:,:3],S[:,3:]);out=[]
    for d in dM:
        q=pd.DataFrame(dict(el,ma=(el['ma']+d)%360));r,v=O._state(q);lt=np.linalg.norm(r-obs,axis=1)/O.CL;p=r-v*lt[:,None];ra,de,D,_=O._sky(p,obs);ov=O.SP['earth'](t+O.TT+.01)-O.SP['earth'](t+O.TT);p2=p+v*.01+.5*O.acc(t+O.TT,r)*1e-4;ra2,de2,_,_=O._sky(p2,obs+ov)
        out.append((ra,de,(ra2-ra)*np.cos(np.radians(de))*15000,(de2-de)*15000,D))
    return np.array(out).transpose(1,2,0),el                         # [quantity after transpose: 5, body, shift]
