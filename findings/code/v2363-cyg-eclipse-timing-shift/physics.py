import numpy as np
from scipy.optimize import brentq
G=6.674e-11; Ms=1.989e30; Rs=6.957e8; Ls=3.828e26; AU=1.496e11; yr=3.156e7; c=2.998e8
def mass_function(A_min,P3_yr,e=0.0,w=0.0):
    """A_min: LTTE semi-amplitude in minutes as in Irwin (A=a12 sini/c * sqrt(1-e^2 cos^2 w))."""
    a12sini=A_min*60*c/np.sqrt(1-e**2*np.cos(w)**2)/AU
    return a12sini,(a12sini**3)/P3_yr**2
def m3_min(f,M12):
    return brentq(lambda m: m**3/(M12+m)**2-f,1e-4,100)
def applegate(A_min,Pmod_yr,P_bin_d,M=1.2,R=1.3,a_Rs=2.45,L=1.5,Mshell_frac=0.1):
    """Applegate (1992) thin-shell estimate. Returns dP/P, dJ, dE, E available over Pmod (L*Pmod), ratio."""
    Pm=Pmod_yr*yr; dPP=2*np.pi*A_min*60/Pm
    Mk=M*Ms; Rk=R*Rs; a=a_Rs*Rs; Pb=P_bin_d*86400
    dJ=-(G*Mk**2/Rk)*(a/Rk)**2*dPP*Pb/(6*np.pi)
    Ms_=Mshell_frac*Mk; Is=2/3*Ms_*Rk**2; Ic=0.08*Mk*Rk**2; Ieff=Is*Ic/(Is+Ic)
    Om=2*np.pi/Pb; dOm=dJ/Ieff
    dE=abs(dOm)*abs(dJ)+dJ**2/(2*Ieff)  # Applegate (1992) with Omega_dr = dOmega
    Eav=L*Ls*Pm
    return dict(dPP=dPP,dJ=dJ,dE=dE,E_avail=Eav,ratio=dE/Eav,dOm_over_Om=abs(dOm)/Om,dLrms=np.pi*dE/(Pm)/ (L*Ls))
if __name__=='__main__':
    import sys
    print(mass_function(30,12)); print(applegate(30,12,0.361815))
