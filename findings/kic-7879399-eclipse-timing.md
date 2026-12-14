---
id: kic-7879399-eclipse-timing
name: "KIC 7879399 · Eclipse timing from Kepler to TESS"
short_description: "Eclipse delays relative to Kepler rose from 16 to 36 minutes across nine TESS sectors."
claim: "In the light curve assigned to KIC 7879399, the mean delay of the two eclipse minima relative to a linear Kepler fit increased from 16.1 to 36.3 minutes across nine TESS sectors."
claim_type: measurement
kind: eclipsing binary timing
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-14"
viewer: figure
images:
  figure: findings/assets/kic-7879399-eclipse-timing/timing.webp
  figure_caption: "Left panel shows the mean eclipse delay against a Kepler-only linear prediction. Right panel subtracts a straight line between the first and last TESS measurements from each series."
  fov_arcsec: 90
  survey: auto
coords:
  ra_deg: 287.12464
  dec_deg: 43.60018
identifiers: ["KIC 7879399", "TIC 158389967", "UCAC4 669-070319"]
summary_rows:
  - {label: "Reference period", value: "0.392697 d"}
  - {label: "TESS sectors", value: "9"}
  - {label: "Individual fits", value: "554 primary, 557 secondary"}
  - {label: "Mean delay", value: "16.1 to 36.3 min"}
reproduce:
  command: "python3 findings/code/kic-7879399-eclipse-timing/replay.py"
  files:
    - {path: findings/code/kic-7879399-eclipse-timing/replay.py, label: "Archive retrieval and replay"}
    - {path: findings/code/kic-7879399-eclipse-timing/inputs.csv, label: "Archive URLs and expected rows"}
    - {path: findings/code/kic-7879399-eclipse-timing/lead.csv, label: "Sector measurements"}
    - {path: findings/code/kic-7879399-eclipse-timing/events.csv, label: "Individual eclipse fits"}
    - {path: findings/code/kic-7879399-eclipse-timing/pixels.py, label: "Endpoint difference images"}
    - {path: findings/code/kic-7879399-eclipse-timing/joined.csv, label: "Reference ephemeris"}
    - {path: findings/code/kic-7879399-eclipse-timing/scan.py, label: "Folded eclipse fits"}
    - {path: findings/code/kic-7879399-eclipse-timing/check.py, label: "Harmonic fits"}
    - {path: findings/code/kic-7879399-eclipse-timing/plot.py, label: "Timing figure"}
    - {path: findings/code/kic-7879399-eclipse-timing/individual.py, label: "Individual fits"}
    - {path: findings/code/kic-7879399-eclipse-timing/fits.csv, label: "Window timings"}
    - {path: findings/code/kic-7879399-eclipse-timing/phase.csv, label: "Phase sensitivity"}
  data_inputs: "Villanova Kepler EB catalog long cadence 7879399.00 and MAST TESS SPOC two-minute light curves for TIC 158389967. See inputs.csv."
credit:
  observed_by: "NASA Kepler and TESS missions"
  measured_by: "Ruturaj Bhosale with OpenAI Codex"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks), timing analysis of a known binary"
data:
  survey: "Kepler and TESS"
  release: "Kepler EB catalog third revision and TESS SPOC sectors 14, 40, 41, 53, 54, 55, 80, 81, 82"
  usage_rules: "Public archive photometry. Derived measurements and code only."
known_check:
  date: "2026-12-14"
  sources: ["Kepler Eclipsing Binary Catalog", "TESS EB Catalog", "VSX", "SIMBAD", "Gaia DR3", "Skydex"]
  result: "Known variable. SIMBAD places eclipsing binary UCAC4 669-070319 at the target. The local VSX query returned ROTSE1 J190830.01+433601.5, a red giant 4 arcsec away in SIMBAD. The Skydex VSX lookup returned no match. Gaia DR3 has three sources within 5 arcsec. No claim of first reporting the variation."
reported_to: "not yet"
---

## Evidence

The [Kepler catalog](https://keplerebs.villanova.edu/overview/?k=7879399) gives a period of 0.392697 days. The system appears in a [2022 study of asymmetric binary light curves](https://doi.org/10.3847/1538-4365/ac770f). Using 15 time windows from Kepler to predict later eclipses, we find that the primary and secondary minima in the TESS light curve both arrive progressively later. A whole-waveform fit to the second orbital harmonic gives delays of 16.3 and 35.6 minutes at the endpoints. Refitting both missions using raw flux changes those harmonic delays by at most 0.12 minute across the nine sectors.

The TESS observations alone show a smaller departure from constant period. The five sector means in 2021 and 2022 fall 2.7 to 2.9 minutes earlier than a line joining sectors 14 and 82. We chose that comparison after inspecting the data. All nine sector means increase in time order. Only one of 362,880 permutations of those whole sector means increases strictly. This post hoc order check does not account for target selection, a period error or correlated timing noise and gives no discovery significance. It is insensitive to a linear change in the reference clock for the adopted cycle count.

## Measured

We used 64,838 Kepler rows with times converted from BJD minus 2,400,000 to BJD minus 2,457,000. For each 100-day Kepler window and each TESS sector, we folded the light curve at the catalog period and epoch 2455075.819465, then fitted a quadratic around each minimum in the median phase profile. We subtracted a straight line fitted to the Kepler timing offsets. The average of the primary and secondary residuals was +16.1 minutes in sector 14, +25.1 in sector 54 and +36.3 in sector 82.

Of 555 primary and 557 secondary windows with measurements on both sides of the fitted centre, 554 and 557 passed a separate local fit. Each had at least 12 good measurements within 15 minutes and at least five on each side. A positive quadratic curvature and a vertex within ten minutes were required. The sector medians of the individual primary and secondary delays were +14.8 and +17.4 minutes in sector 14 and +34.6 and +37.7 minutes in sector 82. Within-sector standard deviations ranged from 0.40 to 0.68 minute. This scatter excludes uncertainty in extrapolating the Kepler clock.

## Inferred

A small period error can account for much of a long-term slope. Dropping the first or last three Kepler windows shifts the sector 82 harmonic estimate across 33.5 to 39.1 minutes. This sensitivity range is descriptive. We have no unique orbital solution or evidence sufficient to identify an additional body.

## Confidence

The timing trend is repeatable by judgment. The waveform and minimum fits share the same data. The individual fits also use the sector centres to choose their windows. Gaia lists three sources within 5 arcsec, including a brighter neighbour. In each of sectors 14 and 82, background-subtracted differences between the shoulders and minima peak at the same aperture pixel for both eclipses in both halves of that sector. Those pixels cannot distinguish all three Gaia sources. We attribute the result to the combined light in the aperture.

## Left out

From 213 shared Kepler and early TESS catalog targets we screened 164 after position, period, epoch and match-quality cuts. We examined five high-ranked cases first, then selected ten more with periods under four days, two catalog depths above 1% and no ID hit in two earlier timing papers. This report covers one of the ten. The other nine showed prior study, unresolved shape changes or weaker timing leverage. The sample was selected for large timing differences. We did not establish survey completeness, a blind recovery rate or a preselection false-alarm probability.

Only the sectors in inputs.csv were used. We kept positive finite flux and TESS QUALITY zero. Unobserved intervals add no eclipse counts. We have no cycle-by-cycle coverage through the years between missions. Kepler long cadence, TESS two-minute cadence and different bandpasses can affect minima.

## Open questions

Could light-curve asymmetry, activity or contaminating flux explain the small curvature within TESS? Independent eclipse timings in the gap and resolved photometry would help separate these effects from orbital evolution.

## Reproduce

Use Python 3.12 with numpy, scipy, pandas, matplotlib, astropy, pillow and requests in a writable copy. Run the command above to download the ten public light curves, check row counts, fit minima and harmonics, regenerate the figure and verify the endpoint delays and counts. Run pixels.py separately for target-pixel checks. Times in lead.csv are BTJD, delays are minutes, and pc and sc count sampled windows while pd and sd require samples on both sides. Kepler and TESS data are provided by NASA, the Kepler Eclipsing Binary Catalog team and MAST.
