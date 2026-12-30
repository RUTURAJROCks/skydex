"""How close can the orbits of XLA157 and XLA236 come to Earth's orbit? 200 orbits drawn from each fit."""
import numpy as np
from fit_orbits import *
R=np.array([[1,0,0],[0,.9174820621,.3977771559],[0,-.3977771559,.9174820621]]); th=np.linspace(0,2*np.pi,2000,endpoint=False); r=(1-.0167**2)/(1+.0167*np.cos(th-np.radians(102.94))); EA=np.c_[r*np.cos(th),r*np.sin(th),0*th]
def moid(p):
    r,v=R@p[:3],R@p[3:]; N=np.linalg.norm; h=np.cross(r,v); w=np.cross(v,h)/GM-r/N(r); A=1/(2/N(r)-v@v/GM); e=N(w); P=w/e; Q=np.cross(h/N(h),P); E=np.linspace(0,2*np.pi,800,endpoint=False)
    X=A*(np.cos(E)-e)[:,None]*P+A*np.sqrt(1-e*e)*np.sin(E)[:,None]*Q; return min(np.sqrt(((x-EA)**2).sum(1).min()) for x in X)
if __name__=='__main__':
    rng=np.random.default_rng(3)
    for k in ('XLA157','XLA236'):
        g=s[s.id==k].sort_values('mjd_utc'); b=fit(g,g.mjd_utc.mean(),[a.roman_distance_au[k]]); C=np.linalg.inv(b.jac.T@b.jac)*max(1,2*b.cost/(2*len(g)-6)); L=np.linalg.cholesky(C+1e-30*np.eye(6))
        S=[p for p in (b.x+L@rng.standard_normal(6) for _ in range(200)) if elem(p)[1]<1]; q=np.array([elem(p)[3] for p in S]); m=np.array([moid(p) for p in S])
        print(k,'closest distance between orbits, au, 5/50/95 per cent:',np.percentile(m,[5,50,95]).round(3),'share under 0.05 au:',np.mean(m<.05).round(2),'| q 16/84 per cent',np.percentile(q,[16,84]).round(3),'share with q<1.3:',np.mean(q<1.3).round(2))
