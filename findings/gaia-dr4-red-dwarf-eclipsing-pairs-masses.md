---
id: gaia-dr4-red-dwarf-eclipsing-pairs-masses
name: "Masses for 18 nearby red-dwarf eclipsing pairs from Gaia DR4 single-visit spectra"
batch_count: 18
short_description: "Weighing both stars in 18 nearby red-dwarf pairs by adding up Gaia's faint single-visit spectra"
claim: "Candidate dynamical masses for both stars in 18 M-dwarf eclipsing binaries (41-154 pc; 7 secure, 11 probable), 10 with total masses better than 20%, from global two-star fits to Gaia DR4 epoch RVS spectra at the TESS eclipse phases. No earlier masses for both stars were found for any of them."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat: ["Eclipsing binary stars", "M dwarf stars", "Stellar masses", "Spectroscopic binary stars"]
moving: false
known_host: true
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-24"
viewer: data-plot

coords:
  ra_deg: 160.837000
  dec_deg: -29.459400
  epoch_mjd: 57936.0

identifiers:
  - "TIC 188043856 = Gaia DR4 5455592086448314496"
  - "TIC 80881609 = Gaia DR4 1084383451586091008"
  - "TIC 81292606 = Gaia DR4 5521361951454614272"
  - "TIC 209456799 = Gaia DR4 5058804419024715776"
  - "TIC 166090445 = Gaia DR4 1660397630369159680"
  - "TIC 95112238 = Gaia DR4 2991334190684094208"
  - "TIC 165407465 = Gaia DR4 1503770755884281344"
  - "TIC 323815440 = Gaia DR4 5196013368409059072"
  - "TIC 146321658 = Gaia DR4 2973251828611016448"
  - "TIC 270275404 = Gaia DR4 6357798963958598272"
  - "TIC 285325548 = Gaia DR4 5647064546010640896"
  - "TIC 281769336 = Gaia DR4 2037815407615040384"
  - "TIC 366072761 = Gaia DR4 2214481981022834560"
  - "TIC 62424078 = Gaia DR4 2459614761240065152"
  - "TIC 137708416 = Gaia DR4 1038274538121307520"
  - "TIC 408474216 = Gaia DR4 1856087094979323264"
  - "TIC 16773734 = Gaia DR4 907830230948640384"
  - "TIC 219225507 = Gaia DR4 4830261237744785408"

images:
  cutouts:
    - src: findings/assets/gaia-dr4-red-dwarf-eclipsing-pairs-masses/masses.webp
      label: "Top: spectra of four pairs by orbital phase, with the fitted velocities. Bottom: masses against infrared brightness, and sizes (filled: secure, open: probable)."

summary_rows:
  - label: result
    value: "18 pairs weighed (7 secure, 11 probable) · 10 with total mass better than 20%"
    dim: "42 pairs in the sample: 19 failed and 5 are unproven"
  - label: known pairs
    value: "CM Dra 0.227 + 0.214 M☉ (published 0.231 + 0.214)"
    dim: "five others agree within about 1.3 errors in total mass; J0552-0044 was not detected"
  - label: controls
    value: "0 of 48 trials on 16 ordinary red dwarfs passed"
    dim: "false rate below about 6%; the controls are fainter than half the targets"
  - label: outside check
    value: "TIC 16773734: six published APOGEE velocities match our orbit"
viewer_data:
  export_pill: "18 red-dwarf pairs weighed with Gaia DR4"
  plot:
    mode: scatter
    x_label: "Total mass expected from infrared brightness (M☉)"
    y_label: "Total mass from Gaia spectra (M☉)"
    legend_pos: bottom-right
    series:
    - label: "Secure (7)"
      color: "#2a78d6"
      style: points
      points:
      - [0.968, 1.025, 0.103]
      - [1.147, 1.240, 0.222]
      - [0.509, 0.509, 0.036]
      - [0.862, 0.927, 0.374]
      - [0.667, 0.705, 0.057]
      - [0.867, 0.963, 0.065]
      - [0.847, 1.064, 0.103]
    - label: "Probable (11)"
      color: "#d64a2a"
      style: points
      points:
      - [0.845, 0.725, 0.102]
      - [1.114, 0.978, 0.225]
      - [1.027, 1.211, 0.383]
      - [1.078, 0.996, 0.270]
      - [1.054, 0.988, 0.316]
      - [1.082, 1.099, 0.148]
      - [0.742, 0.798, 0.254]
      - [0.964, 1.171, 0.168]
      - [0.796, 0.786, 0.194]
      - [0.752, 0.804, 0.184]
      - [0.939, 1.138, 0.150]

reproduce:
  command: python3 findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/replay.py
  files:
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/replay.py
      label: "Refits CM Dra and two of the pairs from the attached spectra, no network needed"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/masses_and_sizes.csv
      label: "All 23 graded pairs: grade, literature, masses, errors, sizes, warning signs"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/all_49_fits.csv
      label: "All 49 fitted stars, with the frozen cuts and the reason each failed one was rejected"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/frozen_cuts.csv
      label: "Gaia neighbours and share of blended visits for all 49"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/third_star_signs.csv
      label: "RUWE, extra light and Gaia eclipse depths"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/apogee.py
      label: "Our orbit of TIC 16773734 against published APOGEE velocities"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/controls.csv
      label: "Ordinary red dwarfs put through the same fit"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/known_pairs_log.txt
      label: "Fits of pairs with published masses"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/sizes_log.txt
      label: "Eclipse fits"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/measure.py
      label: "Mass fits, resampling, shuffles, data splits"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/eccfit.py
      label: "Eccentric orbits"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/radii.py
      label: "Sizes from TESS light curves"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/sizes.py
      label: "Eclipse functions used by radii.py"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/third.py
      label: "Test for a third star"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/table.py
      label: "The acceptance rule"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/ks.py
      label: "Mass from infrared brightness (Mann et al. 2019)"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/final.py
      label: "Final table, grades and group comparisons"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/neigh.py
      label: "The frozen neighbour and blending cuts"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/warn.py
      label: "Warning signs of a third star"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/select2.py
      label: "Sample selection"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/fetch.py
      label: "Downloads from the Gaia archive"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/calib.py
      label: "Controls"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/replay_input.csv
      label: "Periods and epochs for replay.py"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/templates.csv
      label: "Gaia mean spectra of 14 single red dwarfs"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/spectra_CM_Dra_1.csv
      label: "Gaia single-visit spectra, CM Dra"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/spectra_TIC_81292606_1.csv
      label: "Same, TIC 81292606"
    - path: findings/code/gaia-dr4-red-dwarf-eclipsing-pairs-masses/spectra_TIC_166090445_1.csv
      label: "Same, TIC 166090445"
  repo: null
  data_inputs: "Gaia DR4 epoch RVS spectra and epoch photometry (DataLink), TESS light curves (MAST), 2MASS, Oddo et al. (arXiv:2508.13941), DEBCat, APOGEE velocities (Kounkel et al. 2021)."

credit:
  observed_by: "ESA Gaia; NASA TESS; 2MASS; SDSS APOGEE"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "Gaia; TESS; 2MASS; APOGEE"
  release: "Gaia DR4; TESS public light curves"
  usage_rules: "Public"

known_check:
  date: "2026-12-24"
  sources: ["SIMBAD paper lists (mirror)", "Gaia DR4 nss_two_body_orbit and nss_masses", "DEBCat (archived copy)", "AAVSO VSX", "APOGEE double-lined (Kounkel+2021, Skinner+2018)", "LAMOST double-lined (Zheng+2023, Kovalev+2022, 2024)", "LAMOST binaries and variables (Zhang+2022, Tian+2020, Shi+2025)", "GALAH SB2 (Traven+2020)", "CARMENES SB2 (Baroch+2018)", "TESS EBs (Prsa+2022, Kostov+2025, Liu+2026)", "HATNet (Hartman+2011)", "Shkolnik+2010", "GEMS (arXiv:2509.08773)", "Skydex entries and follow-ups"]
  result: "All were known as eclipsing; four were already listed as double-lined. No masses for both stars found. Of the 43 papers SIMBAD lists, those on velocities, double lines, eclipse timing and eclipse catalogues were checked in text or table (Tang+2025 in abstract only); the rest were judged by title. Not usable, so not checked: El-Badry+2018, Li+2021 (LAMOST), Jayasinghe+2023."

reported_to: "not yet"
---

## Plain-language summary
By adding up Gaia's many faint spectra we weighed both stars in 18 nearby eclipsing red-dwarf pairs.

## Introduction
Few red dwarfs have directly measured masses. One Gaia DR4 visit is too noisy to show two stars; all together are not.

## Methods
We fitted all visits with two moving copies of a real red-dwarf spectrum, at TESS eclipse periods (Oddo et al.). A fit had to beat shuffled phases by a rule fixed beforehand.

Six known pairs came back within about 1.3 errors in total mass (GJ 3236 A alone is off by 1.6); a seventh, J0552-0044, was not detected. None of 48 trials on 16 ordinary red dwarfs passed (false rate below about 6%; they are fainter than half the targets).

Changed after seeing fits: a third-star error term and eccentric orbits for five pairs, neither altering which pairs pass; Gaia's own orbits accepted as period support for two; four pairs (three starred below, and 62424078) kept though only TESS supports their periods. Seven of 49 pairs were fitted before our neighbour and blending cuts; all failed and are left out.

## Results
Of 42 pairs, 19 failed, 5 are unproven and 18 have masses: 7 secure, 11 probable. Ten total masses are better than 20%:

| TIC | Grade | Period (d) | A (M☉) | B (M☉) |
|---|---|---|---|---|
| 188043856 | secure | 10.73 | 0.56±0.06 | 0.47±0.04 |
| 80881609 | secure | 1.48 | 0.63±0.09 | 0.61±0.15 |
| 81292606* | secure | 2.54 | 0.28±0.02 | 0.23±0.02 |
| 166090445 | secure | 5.32 | 0.38±0.04 | 0.33±0.02 |
| 95112238* | secure | 2.72 | 0.48±0.04 | 0.48±0.03 |
| 165407465 | secure | 1.59 | 0.57±0.06 | 0.50±0.05 |
| 323815440* | probable | 10.50 | 0.40±0.05 | 0.33±0.06 |
| 366072761 | probable | 7.66 | 0.56±0.09 | 0.54±0.07 |
| 137708416 | probable | 2.92 | 0.60±0.07 | 0.57±0.12 |
| 219225507 | probable | 22.34 | 0.65±0.08 | 0.49±0.08 |

Grades rate how surely two moving stars are seen, not how small the errors are. The table file has the rest. Totals are 1.06 times (median) those expected from infrared brightness. Sizes are 0.97 ± 0.02 times those of catalogued stars in 15 pairs, chosen after the fits; also 0.97 for all 18, with larger scatter. 81292606 carries almost half the weight; without it, 0.97 ± 0.03. Published APOGEE velocities match our orbit of 16773734.

TIC 334409011, a known young star in Lower Centaurus-Crux (Zari 2018; Goldman 2018; Kounkel & Covey 2019; Ratzenböck 2023), is a double-lined eclipsing pair. About half its light seems to come from a third star, so we give no masses.

## Discussion
No earlier masses for both stars were found. Four pairs were already known as double-lined (166090445, 95112238, 16773734, 408474216); Gaia DR4 lists one star's mass in five of 18. TIC 23177901 has a third star (538-day Gaia orbit), so its masses are uncertain; 469431008 is not a measurement. In 323815440, one Gaia point inside an eclipse unexpectedly shows no dip. The published Oddo table gives TIC numbers other stars' positions (61224047: printed declination +34°, catalogued −25°), so we matched by TIC number.
