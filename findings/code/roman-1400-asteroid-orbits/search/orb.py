"""Short-arc heliocentric orbits, vectorised. State: x,y (gnomonic, arcsec) and rates (arcsec/h) as seen at tref from Roman, distance D (au), radial speed (au/day). Sun's gravity (f and g series, order 5), light time."""
import numpy as np
from roman_agent import orbits as O
K2=O.K**2;CL=O.CL;AS=np.pi/180/3600;EPS=O.EPS
_dE=O.SP['earth'].derivative()
class Frame:
    """Tangent frame at (ra,dec) with reference UTC time and observer place."""
    def __init__(s,ra,dec,t,o):
        a,d=np.radians(ra),np.radians(dec);s.u=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]);s.e=np.array([-np.sin(a),np.cos(a),0.]);s.n=np.cross(s.u,s.e);s.t=t;s.R=np.asarray(o,float);s.V=_dE(t+O.TT)
    def xy(s,ra,dec):
        a,d=np.radians(ra),np.radians(dec);v=np.stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)],-1);w=v@s.u;return (v@s.e)/w/AS,(v@s.n)/w/AS
    def rd(s,x,y):
        v=s.u+np.multiply.outer(np.asarray(x)*AS,s.e)+np.multiply.outer(np.asarray(y)*AS,s.n);return np.degrees(np.arctan2(v[...,1],v[...,0]))%360,np.degrees(np.arctan2(v[...,2],np.hypot(v[...,0],v[...,1])))
    def state(s,p):
        """p [M,6] -> heliocentric r,v [M,3] at the emission time of the reference instant."""
        p=np.atleast_2d(p);X,Y=p[:,0]*AS,p[:,1]*AS;w=s.u+X[:,None]*s.e+Y[:,None]*s.n;q=np.sqrt((w*w).sum(1));u=w/q[:,None]
        dw=((p[:,2]*AS*24)[:,None]*s.e+(p[:,3]*AS*24)[:,None]*s.n);du=(dw-u*(u*dw).sum(1)[:,None])/q[:,None]
        return s.R+p[:,4:5]*u,s.V+p[:,5:6]*u+p[:,4:5]*du
    def pred(s,p,t,o,full=False):
        """Predicted x,y [M,N] at UTC times t [N] from places o [N,3]."""
        p=np.atleast_2d(p);r,v=s.state(p);r2=(r*r).sum(1);h=K2/r2**1.5;a=(r*v).sum(1)/r2;b=(v*v).sum(1)/r2-h
        h,a,b=h[:,None],a[:,None],b[:,None];dt=(np.asarray(t)-s.t)[None,:];D=p[:,4:5];lt=0.
        for k in range(3):
            T=dt-lt                                                              # emission time minus reference emission time
            T2=T*T;f=1-h*T2*(.5-.5*a*T-(3*b-15*a*a+h)*T2/24-a*(7*a*a-3*b-h)*T2*T/8);g=T*(1-h*T2/6+h*a*T2*T/4+h*(9*b-45*a*a+h)*T2*T2/120)
            w=f[...,None]*r[:,None,:]+g[...,None]*v[:,None,:]-o[None,:,:];
            if k<2: lt=(np.sqrt((w*w).sum(-1))-D)/CL
        z=w@s.u;x,y=(w@s.e)/z/AS,(w@s.n)/z/AS
        return (x,y,np.sqrt((w*w).sum(-1)),w+o[None]) if full else (x,y)
STEP=np.array([.01,.01,.01,.01,1e-4,1e-5])
def fit(fr,p,t,o,x,y,sg,prior=(.0115,.005),it=12,dmin=.02,sa=None):
    """Levenberg-Marquardt; sg = error across the motion, sa = error along it (arcsec; sa=None: same on both axes). prior on radial speed (mean, sigma au/day) or None.
    Returns p, cov, chi2 (data only), residuals (along, across) in arcsec when sa is given, else (x, y)."""
    p=np.array(p,float);N=len(t);lam=1e-3
    if sa is None: ux,uy,s1,s2=1.,0.,sg,sg
    else: w_=np.hypot(p[2],p[3])+1e-9;ux,uy,s1,s2=p[2]/w_,p[3]/w_,sa,sg
    def ev(q):
        X,Y=fr.pred(q,t,o);dx,dy=x-X,y-Y;return np.concatenate([(dx*ux+dy*uy)/s1,(dy*ux-dx*uy)/s2],1)
    def cost(r,q): return r@r+(((q[5]-prior[0])/prior[1])**2 if prior else 0)
    r=ev(p)[0];c=cost(r,p)
    for k in range(it):
        st=STEP.copy();st[4]=max(1e-5,1e-3*p[4]);Q=p+np.diag(st);J=(r-ev(Q)).T/st                       # d model / d p
        A=J.T@J;g=J.T@r
        if prior: A[5,5]+=1/prior[1]**2;g[5]-=(p[5]-prior[0])/prior[1]**2
        ok=False
        for _ in range(7):
            try: d=np.linalg.solve(A+lam*np.diag(np.diag(A)),g)
            except np.linalg.LinAlgError: lam*=10;continue
            q=p+d
            if q[4]<dmin: q[4]=max(dmin,p[4]/2)
            rq=ev(q)[0];cq=cost(rq,q)
            if np.isfinite(cq) and cq<=c+1e-9: ok=True;break
            lam*=8
        if not ok: break
        dc=c-cq;p,r,c=q,rq,cq;lam=max(lam/10,1e-9)
        if dc<1e-3: break
    try: C=np.linalg.inv(A)
    except np.linalg.LinAlgError: C=np.linalg.pinv(A)
    return p,C,float(r@r),r.reshape(2,N)*np.stack([np.broadcast_to(s1,(N,)),np.broadcast_to(s2,(N,))])
GD=np.exp(np.linspace(np.log(.12),np.log(60),44))
GV=.0115+np.array([-.008,-.004,0,.004,.008])           # typical radial speed at this elongation: +0.0118 au/day (known asteroids)
GRID=np.array([(d,v) for d in GD for v in GV])
def hyps(fr,t,o,x,y,sg,grid=GRID,vmax=1.02):
    """For every (distance, radial speed) solve place and rate; returns params [M,6] and chi2 [M]; unbound ones dropped."""
    M=len(grid);dt=(t-fr.t)*24;w=1/sg**2;W=w.sum();tm=(w*dt).sum()/W;S=(w*(dt-tm)**2).sum()
    b=(w*(dt-tm)*x).sum()/S,(w*(dt-tm)*y).sum()/S;P=np.zeros((M,6));P[:,2],P[:,3]=b;P[:,0]=(w*x).sum()/W-b[0]*tm;P[:,1]=(w*y).sum()/W-b[1]*tm;P[:,4:]=grid
    for k in range(3):
        X,Y=fr.pred(P,t,o);rx,ry=x-X,y-Y
        if k==2: break
        bx,by=(rx*(w*(dt-tm))).sum(1)/S,(ry*(w*(dt-tm))).sum(1)/S;P[:,2]+=bx;P[:,3]+=by;P[:,0]+=(rx*w).sum(1)/W-bx*tm;P[:,1]+=(ry*w).sum(1)/W-by*tm
    c2=((rx**2+ry**2)*w).sum(1);r,v=fr.state(P);E=(v*v).sum(1)*np.sqrt((r*r).sum(1))/(2*K2);ok=(E<vmax)&np.isfinite(c2)
    return P[ok],c2[ok],(W,tm,S)
RO=np.array([[1,0,0],[0,np.cos(EPS),np.sin(EPS)],[0,-np.sin(EPS),np.cos(EPS)]])
def elements(fr,p):
    """a,e,i,node,peri,M(deg),q,r for params [M,6] (a<0 when unbound)."""
    r,v=fr.state(p);r,v=r@RO.T,v@RO.T;R=np.sqrt((r*r).sum(1));h=np.cross(r,v);H=np.sqrt((h*h).sum(1));ev=np.cross(v,h)/K2-r/R[:,None];e=np.sqrt((ev*ev).sum(1));a=1/(2/R-(v*v).sum(1)/K2)
    inc=np.degrees(np.arccos(h[:,2]/H));nod=np.degrees(np.arctan2(h[:,0],-h[:,1]))%360;n=np.stack([-h[:,1],h[:,0],0*H],1);nn=np.sqrt((n*n).sum(1))
    w=np.degrees(np.arccos(np.clip((n*ev).sum(1)/nn/e,-1,1)));w=np.where(ev[:,2]>=0,w,360-w);nu=np.degrees(np.arccos(np.clip((ev*r).sum(1)/e/R,-1,1)));nu=np.where((r*v).sum(1)>=0,nu,360-nu)
    with np.errstate(all='ignore'): E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(np.radians(nu)/2));Ma=np.degrees(E-e*np.sin(E))%360
    return np.stack([a,e,inc,nod,w,Ma,H*H/K2/(1+e),R],1)
