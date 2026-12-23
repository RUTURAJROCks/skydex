---
parent: gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries
id: masses-and-sizes
title: "Masses and sizes for two of the pairs; star 3's orbit is 3.50 d and its eclipses had been seen before"
kind: follow-up
author: Ruturaj Bhosale (@RUTURAJROCks)
date: '2026-12-23'
summary: "Gaia DR4's single-visit spectra give both masses: 0.27 + 0.26 Suns (star 1) and 0.34 + 0.30 Suns (star 3). Star 3 is two similar stars on a 3.50 d orbit. Correction: Glusman et al. (2026) saw its eclipses first, listed under its neighbour at 4.67 d."
evidence:
- label: Star 1, orbit 5.65553 d
  value: "Masses 0.266 ± 0.024 and 0.257 ± 0.025 Msun, mean radius 0.262 ± 0.008 Rsun. Velocity amplitudes 47.2 ± 2.0 and 49.0 ± 2.1 km/s"
- label: Star 3, orbit 3.50177 d
  value: "Masses 0.341 ± 0.032 and 0.301 ± 0.035 Msun, mean radius 0.342 ± 0.012 Rsun. Velocity amplitudes 56.8 ± 3.8 and 64.2 ± 3.4 km/s"
- label: Test on a known pair
  value: "CM Draconis comes back at 0.228 and 0.215 Msun; the published masses are 0.231 and 0.214"
- label: Controls
  value: "Chi2 gain of the two-star orbit: 2525 (star 1), 683 (star 3). Highest of 30 runs with shuffled phases: 2230, 553. Half the period: 2164, 553"
- label: Earlier detection of star 3
  value: "Glusman et al. 2026, AJ 171, 146: TIC 460395530, 4.67 d, 19% deep, rejected as a planet. The lost light lies 1.2 arcsec from star 3 and 8.2 arcsec from that star"
reproduce:
  command: python3 findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/masses.py
  files:
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/masses.py
    label: "Orbits and masses, errors, controls, CM Draconis (about 45 s; add 'splits' for separate parts of the data)"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/sizes.py
    label: "Sizes from the TESS and ZTF eclipses"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/star3.py
    label: "Which star eclipses, Gaia's own light curves and velocities, the neighbour, spot periods, the 4.67 d alias"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/plot.py
    label: "The figure"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/spectra_star1.csv
    label: "Gaia DR4 single-visit spectra of star 1"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/spectra_star3.csv
    label: "The same for star 3"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/spectra_star3_neighbour.csv
    label: "The same for star 3's neighbour"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/spectra_cm_dra.csv
    label: "The same for CM Draconis"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/controls.csv
    label: "Fit results for 17 other red dwarfs"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/templates.csv
    label: "Gaia DR4 mean spectra of six single red dwarfs"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/gaia_velocities.csv
    label: "Gaia DR4 single-visit velocities"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/gaia_g_magnitudes.csv
    label: "Gaia DR4 single-visit G magnitudes"
  - path: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/code/masses-and-sizes/tess_star3_pixels.csv
    label: "TESS sector 51 pixels in and out of five eclipses of star 3"
  data_inputs: "Gaia DR4 DataLink (EPOCH_SPECTRUM_RVS, EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_PHOTOMETRY, MEAN_SPECTRUM_RVS); TESS sector 51 pixels; the ZTF and TESS light curves attached to the entry above"
images:
  figure: findings/followups/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/assets/masses-and-sizes/orbits.webp
  figure_caption: "Top: orbits fitted to Gaia's spectra (lines) and Gaia's own velocity for each visit, which assumes a single star (points). Bottom: TESS eclipses with the fitted model."
---

## Findings
- **Masses.** Gaia DR4 publishes the spectrum of every visit: 54 for star 1, 48 for star 3. One visit is too noisy to show two sets of lines. All visits were therefore fitted together with two copies of a real red-dwarf spectrum moving in opposite directions, with period and phase fixed by the eclipses. Both systems are pairs of similar stars. Their total masses, 0.52 ± 0.05 and 0.64 ± 0.06 Msun, match those expected from their infrared brightness (0.48 and 0.66).
- **Sizes.** The eclipse shapes give mean radii of 0.262 ± 0.008 Rsun (star 1) and 0.342 ± 0.012 Rsun (star 3). Only the average of the two stars is measured.
- **Star 3's orbit is settled: 3.50177 d.** The other option, 1.75089 d with a faint companion, fits the spectra no better than shuffled phases do. Gaia's own velocities also prefer 3.50177 d (log-likelihood higher by 14.4).
- **Correction: star 3's eclipses are not new.** Glusman et al. (2026) list them at 4.67 d on the neighbour 7.9 arcsec away, as a rejected planet candidate. The TESS pixels and Gaia's magnitudes show that star 3 is the one that dims, and 4.67 d is 8/3 of its eclipse spacing, so eclipses 14.0 d apart fit both. In our light curve 4.67 d fails: there are data at a predicted time and no eclipse. New here are the right star, the orbit and the masses.
- **Correction: star 2's period is not new either.** Gaia DR4 lists 0.7529 ± 0.0003 d for it as a rotation period. That is the eclipse period, 0.75307 d.
- **Probably four red dwarfs.** Glusman et al. report two sets of lines in the neighbour. Its velocity, -6.2 ± 1.8 km/s in Gaia DR4, matches the -6.5 ± 1.8 of star 3's fitted orbit. (Gaia DR4's own mean for star 3, -41.0 ± 2.7, assumes a single star.) That the two pairs orbit each other is an inference.
- **Controls.** Seventeen other red dwarfs were fitted with the same periods and phases (`controls.csv`; their spectra are not attached). Sixteen gain at most 24 in chi2 over one fixed star, against about 250 (star 3) and 660 (star 1). The other gains 76 and is a binary itself: Gaia DR4 lists an 89.5 d orbit. A separate scan of the spectra alone, without the eclipses, finds the same two orbits: 5.656 and 3.502 d (code not attached).
- **Gaia's own light curves agree.** For stars 1, 2 and 3, every visit fainter by more than 0.05 mag falls in a predicted eclipse.
- **Limits.** The two sets of lines are not seen by eye in any one spectrum. Separate parts of the data give amplitudes of 43-52 km/s (star 1) and 50-70 km/s (star 3). The largest disagreement is in star 1: its calcium lines alone give 0.31 + 0.29 Msun and the rest of the spectrum 0.19 + 0.20, a 2.5 sigma difference. Star 2 is too faint for this method. One good spectrum near a quarter of an orbit after eclipse would test the masses directly.
- **SIMBAD**, offline before, was checked on 2026-12-23: star 1 is the known fast-moving star G 90-22 and star 2 is listed too, neither as eclipsing; star 3 is not listed.
