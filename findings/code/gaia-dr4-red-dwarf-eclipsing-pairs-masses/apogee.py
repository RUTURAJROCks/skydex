"""TIC 16773734: our Gaia orbit, fixed beforehand, against the three published APOGEE epochs with two velocities each (Kounkel et al. 2021, AJ 162, 184, table 3; HJD - 2400000)"""
import numpy as np
P, T0 = .728077, 58842.7402; g, KA, eA, KB, eB = 2.75, 96.5, 10.83, 122.75, 18.015
K = [(58100.010, 74.0, 1.1, -77.7, 2.3), (58100.998, -89.61, .98, 120.7, 1.5), (58101.846, -47.7, 1.2, 69.1, 2.6)]; c = 0
for t, a, ea, b, eb in K:
    p = ((t - T0) / P) % 1; s = np.sin(2 * np.pi * p); x, y = g - KA * s, g + KB * s; za, zb = (a - x) / np.hypot(ea, eA * s), (b - y) / np.hypot(eb, eB * s); c += za ** 2 + zb ** 2
    print("phase %.3f  star A predicted %6.1f published %6.1f (%+.1f sigma)   star B predicted %6.1f published %6.1f (%+.1f sigma)" % (p, x, a, za, y, b, zb))
print("chi2 %.1f for 6 velocities, nothing adjusted (which star is which was not labelled; the other assignment gives over 1000)" % c)
