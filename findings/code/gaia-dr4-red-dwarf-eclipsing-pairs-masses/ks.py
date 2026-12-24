"""Mann et al. 2019 mass from 2MASS Ks (n = 5), for two stars of mass ratio q"""
import numpy as np
from scipy.optimize import brentq
A = (-.642, -.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4); mk = np.linspace(4, 11, 701); mm = 10 ** np.polyval(A[::-1], mk - 7.5); MKof = lambda m: np.interp(m, mm[::-1], mk[::-1])
def ksmass(MK, q):       # total mass of two dwarfs of mass ratio q that together have this M_Ks (nan outside 0.075-0.75 Msun)
    f = lambda m: -2.5 * np.log10(10 ** (-.4 * MKof(m)) + 10 ** (-.4 * MKof(q * m))) - MK; lo, hi = .08 / min(q, 1), mm.max() / max(q, 1)
    return (1 + q) * brentq(f, lo, hi) if f(lo) * f(hi) < 0 else np.nan
