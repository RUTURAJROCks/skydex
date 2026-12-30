"""Orbital elements (ecliptic J2000, Sun-only) from positions.csv, tested against the first and last sighting."""
from fit_orbits import *
from multiprocessing import Pool
R=np.array([[1,0,0],[0,.9174820621,.3977771559],[0,-.3977771559,.9174820621]]); k_=0.01720209895
def full(p):
    r,v=R@p[:3],R@p[3:]; N=np.linalg.norm; h=np.cross(r,v); ev=np.cross(v,h)/GM-r/N(r); e=N(ev); A=1/(2/N(r)-v@v/GM); P=ev/e; Q=np.cross(h/N(h),P)
    E=np.arctan2(r@Q/np.sqrt(1-e*e)/A, r@P/A+e); node=np.arctan2(h[0],-h[1]); n_=np.array([np.cos(node),np.sin(node),0]); w=np.arctan2(np.cross(n_,P)@h/N(h),n_@P); g=np.degrees
    return A,e,g(np.arccos(h[2]/N(h))),g(node)%360,g(w)%360,g(E-e*np.sin(E))%360
def place(el,t,O):   # el at t (TT); returns RA, Dec with light time
    A,e,i,nd,w,M=el; i,nd,w=map(np.radians,(i,nd,w)); tau=0
    for _ in range(5):
        m=np.radians(M)+k_/A**1.5*(t-tau); E=m
        for _ in range(60): E=E-(E-e*np.sin(E)-m)/(1-e*np.cos(E))
        X,Y=A*(np.cos(E)-e),A*np.sqrt(1-e*e)*np.sin(E); P=np.array([(np.cos(w)*np.cos(nd)-np.sin(w)*np.sin(nd)*np.cos(i))*X+(-np.sin(w)*np.cos(nd)-np.cos(w)*np.sin(nd)*np.cos(i))*Y,(np.cos(w)*np.sin(nd)+np.sin(w)*np.cos(nd)*np.cos(i))*X+(-np.sin(w)*np.sin(nd)+np.cos(w)*np.cos(nd)*np.cos(i))*Y,np.sin(w)*np.sin(i)*X+np.cos(w)*np.sin(i)*Y]); P=R.T@P-O; tau=np.linalg.norm(P)/C
    return np.degrees(np.arctan2(P[1],P[0]))%360,np.degrees(np.arcsin(P[2]/np.linalg.norm(P)))
def one2(k):
    g=s[s.id==k].sort_values('mjd_utc'); t0=round(g.mjd_utc.mean(),3); b=fit(g,t0,[a.roman_distance_au[k]]); el=full(b.x)
    f=tuple(round(x,n) for x,n in zip(el,(6,6,5,5,5,5))); w=[]
    for z in (g.iloc[0],g.iloc[-1]):
        r,d=place(f,z.mjd_utc+69.184/86400-t0,z[['roman_x_au','roman_y_au','roman_z_au']].values.astype(float)); w.append(np.hypot((r-z.ra_deg)*np.cos(np.radians(d)),d-z.dec_deg)*3600)
    return (k,*f,round(t0+2400000.5,3),max(w))
if __name__=='__main__':
    with Pool(4) as p: t=pd.DataFrame(p.map(one2,list(a.index),chunksize=8),columns='id a e i node peri M epoch_jd miss'.split()).set_index('id')
    print('own elements against first/last sighting, arcsec: median',t.miss.median().round(3),'max',t.miss.max().round(3)); t.to_csv(B+'elements.csv')
