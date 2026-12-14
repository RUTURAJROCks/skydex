"""Unit check of Inacio et al. 2024 (MNRAS 529, 2967) third-body a sin i values.
KIC 4647652 is in both Inacio Appendix A (a sin i = 693.7 'au', e = 0.313, w = 210.9 deg)
and Conroy et al. 2014 (J/AJ/147/45/table4: LTTE amplitude 239 +- 9 s).
If O-C is in minutes but c was taken in au/day, the tabulated a sin i is 1440x too large."""
import numpy as np
AU_LS = 499.004784           # light-seconds per au
def amp_s(asini_au, e, w_deg):  # LTTE semi-amplitude in seconds
    return asini_au * AU_LS * np.sqrt(1 - (e * np.cos(np.radians(w_deg)))**2)
print("KIC 4647652 as tabulated (au):    %.0f s" % amp_s(693.7, 0.313, 210.9))
print("KIC 4647652 tabulated/1440:       %.1f s   (Conroy 2014: 239 +- 9 s)" % amp_s(693.7/1440, 0.313, 210.9))
print("KIC 12305537 as tabulated:        %.1f min" % (amp_s(1.95, 0.707, 4.8)/60))
print("KIC 12305537 tabulated/1440:      %.2f s" % amp_s(1.95/1440, 0.707, 4.8))
