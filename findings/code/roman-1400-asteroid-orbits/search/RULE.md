# Selection rule, frozen on the pilot (bands 6-8, Dec -5.30 to -4.55) on 30 Dec 2026, 06:33 IST, before the rest of the field was linked

**Detections.** Single-exposure catalogue sources with semimajor axis 0.12-3.5 arcsec and no source within 0.3 arcsec in any image taken more than 1 h earlier or later (a source 1.5 mag or more fainter does not count). Seeds use only uncrowded ones: at most 2 other leftovers within 6 arcsec and 10 within 20 arcsec in the same image, no source brighter than 20 within 3-5 arcsec, warning_flags 0.
**Tracklets.** 2 or more detections in one visit (within 30 min), 1.5-45 arcsec/h, trail direction and size compatible with the motion, Kron magnitudes within 1.6.
**Links.** Two tracklets of different visits (1-36 h apart; 60 h above 18 arcsec/h) that meet half-way with equal speeds; then a heliocentric orbit (Sun's gravity, light time, Roman's own position) is grown visit by visit, adding detections within 4.5 sigma. Position errors: along the motion 0.022 (+) 0.0042 x rate x sqrt(8/SNR), across 0.025 + 0.0012 x rate arcsec, both enlarged above 22 arcsec/h.
**Accepted object ("solid"), all of:**
1. 3 or more passes, 5 or more detections, arc 20 h or more, rate 2.5 arcsec/h or more;
2. chi2 per degree of freedom below 2.5 (3.5 with 8 or more detections);
3. found on at least 25% of the exposures that cover its path; 2 or more visits with 2 or more detections;
4. above 25 arcsec/h also: 6 or more detections, brightness scatter below 0.8 mag, and found on 50% of the exposures (35% if 3 visits have 2 or more detections).
**Duplicates.** Tracks sharing 2 detections, or within 3 arcsec at the same speed, count once.
**Known** = a catalogued asteroid within 3 arcsec and 0.3 arcsec/h. **Possibly known** = a catalogued asteroid of uncertainty 4 or worse (or none given) whose orbit, slid by up to about 1 degree along its path, comes within 60 arcsec with a motion equal to 0.5 arcsec/h.
**Tiers.** A = 4 or more visits, arc over 2 days, chi2/dof below 2, not possibly known. B = the rest.

What was changed while tuning (pilot only): larger position errors and a longer link window for fast objects were added after three known asteroids at 28-34 arcsec/h had been missed; this let in about 18 false fast tracks (5-8 detections, odd orbits), so condition 4 was added. The chi2 limit for 8 or more detections was raised from 2.5 to 3.5 after the known asteroid 2008 CB47 was lost at 2.6.

## Changes made after the rule was frozen (06:33 IST), all disclosed
The acceptance rule itself (visits, passes, arc, fit, found fraction, speed conditions) was not changed. These were:
1. **Search code (07:15).** The first full run recovered 86% of the testable known asteroids of V 19-25 (235 of 274; the pilot had 79 of 82), because the visits at the field edges are spaced irregularly. Two changes to how links are started: a short track may now span two filters of consecutive passes, and two short tracks may be up to 60 h apart at every speed (before: 36 h for slow ones). The whole field was rerun. Unmatched objects went from 262 to 277. I made this change after seeing the 262, but chose it by looking only at missed known asteroids. The first run is kept in `work/v1/`.
2. **Controls.** Only runs made with the changed code are counted (`work/control_tracks.csv`); the older ones are in `work/v1/`.
3. **"Known" widened slightly.** An object is also called known if it is within 15 arcsec of a catalogued asteroid with uncertainty 0-3 and moves at the same speed within 0.02 arcsec/h. This changed one object (2015 FY475, 5.9 arcsec away).
4. **"Possibly known" uses every catalogued body with uncertainty 2 or worse**, not only 4 or worse. This can only move objects out of the unmatched list.
5. **Image check** was done after the count, on 38 objects. It does not change the count; failures are named in `asteroids.csv` (column `image_check`).
