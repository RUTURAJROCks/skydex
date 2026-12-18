---
id: roman-1054-bulge-ir-variables-wfi06-18
name: "113 Strong Infrared Variable-Star Candidates on Roman Detectors WFI06–18 of the Same Galactic-Centre Bulge Pointing"
batch_count: 113
short_description: "113 faint stars near the Galactic Centre that changed brightness within 5 hours, on Roman detectors WFI06–18"
claim: "113 point sources on Roman WFI detectors 06–18 of program 1054's bulge pointing (2–35′ from Sgr A*, F146, 35 exposures over 5.0 h on 2026-09-29/30) vary by 0.09–0.66 mag with time-correlated light curves that pass a visit-group-shuffle control (193 passes vs about 18.6 expected by chance over the 13 detectors) and a pixel-level check, and survive every vetting test; another 61 passes are weaker and are not claimed here. 18 passes are known (five catalogued eclipsing binaries recovered blind, Gaia DR4 or VVV variables, or stars already on Skydex) and one failed the pixel test; none of these is claimed. As of 2026-12-15 none of the 113 is in AAVSO VSX (5″), or the OGLE-IV bulge eclipsing-binary catalogue (the VVV variable list was also queried, but its canary failed, so that non-match is unverified), and none of the 2 with a Gaia DR4 source within 1″ is flagged variable there; a Gaia DR4 non-variable score is evidence against a star, not for novelty, and is noted per star. They are candidates; the control expects about 19 chance passes among all 193 passes, most, not all, of them probably among the unclaimed weaker ones; how many fall among the claimed stars is not known, and the permutation tail makes 30 or more chance passes possible."
claim_type: new discovery
status: candidate
kind: variable-star-candidates
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-15"
viewer: data-plot

images:
  cutouts:
    - src: findings/assets/roman-1054-bulge-ir-variables-wfi06-18/lead_max.webp
      label: "Lead candidate WFI14 12678 at its brightest · Roman WFI14 F146 · 2026-09-29 23:46 UT"
    - src: findings/assets/roman-1054-bulge-ir-variables-wfi06-18/lead_min.webp
      label: "Lead candidate WFI14 12678 at its faintest · same display stretch · 2026-09-29 21:26 UT"
    - src: findings/assets/roman-1054-bulge-ir-variables-wfi06-18/top12_lightcurves.webp
      label: "The 12 largest-amplitude strong candidates (WFI06–18), all from the same 35 exposures"
  cutout_label: "Roman WFI F146 (WFI14), detector frame, not rotated · same display stretch in both frames"
  crosshair: [0.50, 0.50]
  fov_arcsec: 2.75
  scale_label: "2.75″ across · 25 × 25 native 0.11″ pixels, enlarged without smoothing"

coords:
  ra_deg: 266.448450
  dec_deg: -29.016008
  epoch_mjd: 61312.96

identifiers:
  - "Roman-1054 WFI14 star 12678 (lead)"
  - "Companion entries: roman-1054-bulge-ir-variables (WFI01) and roman-1054-bulge-ir-variables-wfi02-05 (WFI02–05), same exposures"

summary_rows:
  - label: batch
    value: "113 strong candidates · Δ 0.09–0.66 mag in 5 h"
    dim: "WFI06 10 · WFI07 13 · WFI08 13 · WFI09 10 · WFI10 7 · WFI11 4 · WFI12 8 · WFI13 5 · WFI14 3 · WFI15 6 · WFI16 14 · WFI17 12 · WFI18 8 · from 254,782 stars with ≥ 80% coverage · 61 weaker passes not claimed"
  - label: lead
    value: "WFI14 12678 · 0.57 mag (5–95%), η 0.087"
    dim: "pixel-level aperture ratio 1.78 (r = 2 px) / 1.66 (3 px) vs catalog 1.77 · holds in both interleaved halves · all 35 exposures · no vetting flag"
  - label: control
    value: "193 pass vs about 18.6 expected (visit groups shuffled as blocks)"
    dim: "per detector (WFI06→18) 1.70 / 1.39 / 1.85 / 1.94 / 1.59 / 1.20 / 0.75 / 0.78 / 1.11 / 1.19 / 1.39 / 1.87 / 1.86 in 100 fresh permutations; heavy tail (single permutations reached 14) · each detector's cut was set on 20 permutations; these 100 are a separate set used only to estimate false positives"
  - label: known variables recovered blind
    value: "5 eclipsing binaries (WFI07 4498, WFI08 6471, WFI09 1993, WFI11 221, WFI12 2787)"
    dim: "5 of 7 measured catalogued eclipsing binaries with P < 1 d on WFI06–18 · 0 of 17 other measured catalogued variables (slow or low-amplitude; expected in 5 h) · no blind recovery on 8 of the 13 detectors"
  - label: not listed in
    value: "AAVSO VSX (5″) · OGLE-IV bulge eclipsing binaries · Gaia DR4 variability flag (where a DR4 source exists) · VVV variable list queried but its canary failed (unverified)"
    dim: "checked 2026-12-13/15 UTC · SIMBAD lists 2 of the 113 (non-variable entries), Gaia DR3 has a source within 1″ for 2 · 79 of 113 have a VIRAC2 counterpart within 1″ (VVV sees them as stars) · the VVV variable list does not contain the in-field canary, so its non-match is weak"
  - label: data
    value: "Roman WFI program 1054 (CAR-910 Early GBTDS) · F146 · 35 × 66 s · detectors WFI06–18"
    dim: "2026-09-29 20:37 to 2026-09-30 01:38 UT · public commissioning data (AWS open data)"

viewer_data:
  export_pill: "113 more IR variable candidates near the Galactic Centre · Roman WFI program 1054, WFI06–18"
  plot:
    mode: time
    x_label: "Hours since 2026-09-29 20:38 UT (mid-exposure)"
    y_label: "Relative flux, Roman F146 (ensemble-calibrated)"
    y_ref: 1.0
    legend_pos: bottom-right
    series:
    - label: "Lead candidate WFI14 12678 · 35 exposures, PSF flux ± 1σ"
      color: "#2563eb"
      style: points
      points:
      - [0.0000, 0.70412, 0.00590]
      - [0.0228, 0.69114, 0.00567]
      - [0.0456, 0.70367, 0.00591]
      - [0.0684, 0.68191, 0.00466]
      - [0.0912, 0.67434, 0.00480]
      - [0.7843, 0.64657, 0.00589]
      - [0.8071, 0.61872, 0.00567]
      - [0.8299, 0.62804, 0.00518]
      - [0.8527, 0.62191, 0.00497]
      - [0.8755, 0.63056, 0.00552]
      - [1.5691, 0.77910, 0.00451]
      - [1.5919, 0.77689, 0.00439]
      - [1.6147, 0.79628, 0.00566]
      - [1.6375, 0.84012, 0.00509]
      - [1.6603, 0.79758, 0.00451]
      - [2.3546, 0.99026, 0.00408]
      - [2.3774, 0.99610, 0.00431]
      - [2.4002, 1.00419, 0.00452]
      - [2.4230, 1.00000, 0.00430]
      - [2.4458, 1.01476, 0.00502]
      - [3.1385, 1.10578, 0.00460]
      - [3.1613, 1.04748, 0.00438]
      - [3.1841, 1.03943, 0.00361]
      - [3.2069, 1.03821, 0.00459]
      - [3.2297, 1.04433, 0.00379]
      - [3.5666, 1.03874, 0.00395]
      - [3.5894, 1.03133, 0.00376]
      - [3.9226, 1.00194, 0.00490]
      - [3.9454, 1.05195, 0.00410]
      - [4.2775, 1.04669, 0.00390]
      - [4.3003, 1.03999, 0.00357]
      - [4.6301, 1.01179, 0.00423]
      - [4.6529, 1.01600, 0.00426]
      - [4.9841, 1.04244, 0.00406]
      - [5.0069, 1.06602, 0.00511]

reproduce:
  command: python3 findings/code/roman-1054-bulge-ir-variables-wfi06-18/recompute.py
  files:
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/recompute.py
      label: "Recomputes each claimed candidate's amplitude, von Neumann eta, detector cut and 1,000 per-star visit-group shuffles from the two CSVs (numpy + pandas)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/candidates.csv
      label: "All 193 group-cut passes on WFI06–18: tier (strong / lower-confidence / known / removed), reason, every vetting statistic"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/lightcurves.csv
      label: "Roman F146 light curves of the 113 claimed (strong) stars (catalog PSF photometry, ensemble-calibrated)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/false_positives_fresh_permutations.txt
      label: "Output of fresh_permutations_wfi06_18.py: per-detector cut re-derived and checked against the pass list, then 100 fresh visit-group permutations"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/known_check_log.csv
      label: "Every catalogue query (service, radius, UTC time, canary, status) for the 193 passes: SIMBAD, Gaia DR3, VSX, OGLE II/213, Dong+2017 and VVV via ESO TAP"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/gaia_dr4_check.csv
      label: "Gaia DR4 counterpart (1″), phot_variable_flag and variability-table lookups; canary WFI02 1527"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/skydex_duplicate_check.csv
      label: "Passes that coincide with stars already in Skydex entries (all set to known, not claimed)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/split_half.csv
      label: "Interleaved split-half test for every pass"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/stamp_metrics.csv
      label: "Stamp numbers supporting the visual inspection (non-finite pixels, bright pixels within 5 px, sky)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/visual_flags_wfi09-18.csv
      label: "Visual-inspection flags for WFI09–18 (WFI06–08 flags are in finalize_wfi06_18_cloud.py)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/canaries_wfi06-18.csv
      label: "Catalogued variables within 0.3″ of a Roman star on WFI06–18 (detector_canaries.py)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/completeness.txt
      label: "Output of completeness.py: catalogued variables measured by Roman and how many pass"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/completeness.py
      label: "Completeness from canaries_wfi06-18.csv"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/finalize_wfi06_18_cloud.py
      label: "Applies the tier rules (known, pixel, edge, dropouts, untested neighbour, near-cut, visual, vet flags); docstring lists every change"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/build_vetted_wfi06_18.py
      label: "Combines vet.py output and the pixel check"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/run_detector.py
      label: "Pipeline driver: same 35 exposures as WFI01 on another detector (needs the project's roman_agent package)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/vet.py
      label: "Dither-repeat, neighbour, local-systematics, position/background correlation and saturation tests"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/pixcheck.py
      label: "Aperture photometry from the L2 images at each star's brightest and faintest exposure; stamps and inspection sheets"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/pixcheck_run.py
      label: "Runs pixcheck.py over detectors with network timeouts and retries"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/split_half_wfi06_18.py
      label: "Interleaved split-half test"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/fresh_permutations_wfi06_18.py
      label: "False positives from 100 fresh permutations per detector"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/known_check.py
      label: "SIMBAD / Gaia DR3 / VSX / VizieR catalogue lookups with canaries (Harvard and IDIA VizieR mirrors)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/known.py
      label: "Canaried lookup helpers used by known_check.py"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/vvv_check.py
      label: "VVV lookups via ESO TAP (VIRAC2, VVV_VAR_V2, bulge PSF photometry); canary OGLE-BLG-ECL-098452"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/gaia_dr4_check_wfi06_18.py
      label: "The Gaia DR4 query (astroquery)"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/dup_check_wfi06_18.py
      label: "Duplicate check against the WFI01 and WFI02–05 lists and Skydex entries mentioning program 1054"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/stamp_metrics_wfi06_18.py
      label: "Computes stamp_metrics.csv"
    - path: findings/code/roman-1054-bulge-ir-variables-wfi06-18/detector_canaries.py
      label: "Finds catalogued variables in each detector's footprint for blind-recovery checks"
  repo: null
  data_inputs: "Public NASA Roman WFI program 1054 on the AWS open-data bucket: https://stpubdata.s3.amazonaws.com/roman/public/1054/L4/ (the same 35 F146 exposures as the WFI01 and WFI02–05 entries, detectors wfi06–wfi18) and the matching L2 _cal.asdf images for the pixel check."

credit:
  observed_by: "NASA Roman Space Telescope (WFI), commissioning program 1054, PI T. Barclay"
  measured_by: "STScI Roman pipeline L4 source catalogs (PSF photometry); pixel checks by the submitter"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "Roman Space Telescope WFI"
  release: "Public commissioning data, AWS s3://stpubdata/roman/public/1054 (files dated 2026-12-09)"
  usage_rules: "Public, non-proprietary"

known_check:
  date: "2026-12-15"
  sources: ["SIMBAD (2″)", "Gaia DR3 (1″)", "AAVSO VSX (5″)", "OGLE bulge periodic II/213 (2″)", "OGLE-IV bulge eclipsing binaries J/AcA/66/405 and VSX footprint search", "Dong+2017 Galactic-centre variables J/MNRAS/470/3427 (1″)", "Gaia DR4 gaia_source phot_variable_flag and vari tables (1″)", "VVV via ESO TAP: VIRAC2, VVV_VAR_V2, MW_BULGE_PSFPHOT (1″)", "Skydex entries mentioning program 1054"]
  result: "No claimed star matched VSX (canary Betelgeuse), the OGLE-IV eclipsing-binary footprint search (which returned the five known binaries recovered blind), the VVV variable list or a Gaia DR4 variability flag (canary WFI02 1527 flagged VARIABLE; checked 2026-12-13). 2 claimed stars have non-variable SIMBAD entries (WFI13 13561 ([MES2015] 1330) and WFI17 5622 (SPICY 61331)); 2 have a Gaia DR3 source within 1″ (WFI09 12008, WFI09 8569) and 2 a Gaia DR4 source (WFI09 8569, WFI09 12008), all NON_VARIABLE in DR4. A Gaia DR4 non-variable score with many observations counts against a star (DR4 does flag variables this faint here, e.g. WFI11 4966 at G ≈ 21); two saturated stars were demoted for this reason (see Left out). The CDS VizieR primary returned 404 during the cloud rerun of 2026-12-15, so VizieR queries went to the Harvard and IDIA mirrors; every SIMBAD, Gaia DR3 and VSX path returned its canary. OGLE II/213 has no canary and Dong+2017's canary only shows the query works near Sgr A*; their non-matches are logged but not counted. VIRAC (II/364) and VVV DR4.2 (II/376) through VizieR failed their canary for all 193 stars; those error rows are omitted from the attached log and replaced by ESO TAP queries, where VIRAC2 and the bulge PSF catalogue returned the canary OGLE-BLG-ECL-098452 and the VVV variable list did not (it does not list that star), so a VVV-variable non-match is weak evidence. 79 of the 113 have a VIRAC2 source within 0.5″ (an ordinary counterpart, not a variable listing). Known passes, not claimed: 18 (five recovered eclipsing binaries, four Gaia DR4 variables, one VVV variable, and stars already on Skydex)."

reported_to: "not yet"
---

## Evidence
- **Same pipeline, same night, thirteen more detectors.** The WFI01 and WFI02–05 entries used 35 F146 exposures of one Roman bulge pointing. These are the same exposures read from detectors WFI06–18 (`run_detector.py`): 254,782 stars with ≥ 80% coverage. All 13 detectors were rebuilt from the public bucket on 2026-12-15, and the group-cut pass lists reproduce the earlier run's 193 candidates exactly. Statistics, controls and checks are those of the WFI02–05 entry.
- **The visit-group control.** The 35 exposures fall into 10 visit groups (5,5,5,5,5,2,2,2,2,2). On each detector, whole groups were permuted and the η cut set to give ≤ 1.0 false positive per permutation over 20 permutations (0.340–0.490; WFI07–18 cuts were not logged by the first run and were re-derived the same way and checked against the pass lists, `fresh_permutations_wfi06_18.py`). **100 fresh permutations per detector give 1.70 / 1.39 / 1.85 / 1.94 / 1.59 / 1.20 / 0.75 / 0.78 / 1.11 / 1.19 / 1.39 / 1.87 / 1.86 false positives (WFI06→18), about 18.6 in total against 193 real passes.** The distribution has a heavy tail: P(≥ 3) is 0.05–0.26 per detector, and single permutations reached up to 14.
- **Blind recovery of known variables.** Five catalogued eclipsing binaries pass without being looked for: WFI07 4498 (OGLE-BLG-ECL-105022, P = 0.373 d), WFI08 6471 (OGLE-BLG-ECL-106499, 0.527 d), WFI09 1993 (Gaia DR3 4057267484972673536, 0.306 d), WFI11 221 (OGLE-BLG-ECL-099891, 0.275 d) and WFI12 2787 (OGLE-BLG-ECL-101453, 0.275 d). On WFI06–18, 24 catalogued variables are measured by Roman and 5 pass: 5 of 7 eclipsing binaries with P < 1 d and 0 of 17 others (`completeness.py`). Eight detectors (WFI06, 10, 13–18) have no recovered known variable, so there the pipeline is untested by a canary.
- **The pixels agree.** At each star's brightest and faintest exposure, aperture photometry from the L2 images (radius 2 and 3 px, 6–10 px sky annulus) gives a brightening at least half the catalog's at both radii for all 113 claimed stars (`pixcheck.py`, all 13 detectors). 9 other passes fall short at one radius and are not claimed; WFI16 23366 fails at both radii and is removed. 7 claimed stars have a marginal ratio (less than 0.6 of the catalog's at one radius). The pixel test has not been run on non-variable stars, so its false-pass rate is not known.
- **Holds in interleaved halves.** Alternate visit groups make two halves that each span the full 5 h (`split_half_wfi06_18.py`). 97 of 113 strong candidates are below the field's 1st percentile of η in both halves. The test misses real variables too, as the known binary WFI02 1527 showed in the WFI02–05 entry.
- **Not a dither, neighbour or detector effect (`vet.py`).** A pixel-position effect would repeat between visit groups k and k+5 (same dither position); every pass whose two blocks correlate at r > 0.5 with a same-sign repeat > 0.02 mag carries a `dither` flag and is not claimed (all 37 such passes here). Light curves correlated with x, y or background at |r| > 0.7, or with a local median trend > 0.05 mag, would also be flagged; none of the claimed stars is. Stars whose neighbour test could not run were checked against the L4 catalogue: a source more than 3× brighter within 2″ demotes them; 9 claimed stars have no such neighbour and their neighbour test is marked as not run.
- **Visual inspection.** Bright and faint stamps of every pass were inspected with the catalog position marked. WFI06–08 were inspected during the main review; WFI09–18 by a separate inspection pass using the WFI02–05 standard (`visual_flags_wfi09-18.csv`), supported by `stamp_metrics.csv`. 10 passes were set aside on inspection (below); none was removed.
- **Rules (same as WFI02–05; changes disclosed).** A pass is not claimed if it is within 25 px of a detector edge, misses two or more visit groups or has too few dither pairs, has an untested neighbour > 3× brighter within 2″, fails the pixel test at one radius, carries a vet flag, or was flagged on inspection. **Changed after seeing the WFI02–05 results:** that entry demoted one named star for failing three ways; here this is a rule (η within 5% of the cut AND fails an interleaved half AND pixel ratio < 0.6), which demotes WFI11 19390, WFI14 4925. **Added in the 2026-12-15 rerun, before the final tiers were looked at:** stars already on Skydex count as known; the known-object log is the cloud rerun (Harvard/IDIA mirrors) plus ESO TAP for VVV; a stamp-metric flag (WFI08 13578, stamp cut by the detector edge).

## Measured
### Strong candidates (113, claimed)
Instrumental magnitude is −2.5 log₁₀(PSF flux in DN/s); η is the von Neumann ratio (lower = smoother in time); "pixel" is the aperture ratio at r = 2 px over the catalog ratio between the brightest and faintest exposure.

| star | RA (°) | Dec (°) | inst. mag | Δ (5–95%) | η | pixel / catalog | notes |
|---|---|---|---|---|---|---|---|
| WFI06 5066 | 266.894360 | -29.047094 | -11.68 | 0.52 | 0.033 | 1.73/1.64 |  |
| WFI06 16775 | 266.841683 | -29.008757 | -11.53 | 0.40 | 0.047 | 1.48/1.52 |  |
| WFI06 17546 | 266.914842 | -29.132050 | -9.53 | 0.48 | 0.067 | 1.50/1.62 |  |
| WFI06 8002 | 266.845412 | -29.058832 | -12.81 | 0.30 | 0.162 | 1.28/1.39 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI06 9663 | 266.894790 | -29.057326 | -11.00 | 0.22 | 0.198 | 1.25/1.30 |  |
| WFI06 12707 | 266.867420 | -28.992681 | -12.51 | 0.33 | 0.204 | 1.37/1.50 |  |
| WFI06 15765 | 266.833144 | -29.072703 | -11.14 | 0.28 | 0.220 | 1.38/1.36 |  |
| WFI06 13063 | 266.861669 | -29.012413 | -12.19 | 0.37 | 0.271 | 1.41/1.48 | marginal pixel ratio |
| WFI06 2213 | 266.911637 | -29.028812 | -12.41 | 0.27 | 0.292 | 1.24/1.33 | fails one interleaved half |
| WFI06 6452 | 266.910438 | -29.032153 | -10.92 | 0.11 | 0.408 | 1.09/1.13 | fails one interleaved half |
| WFI07 15408 | 266.864012 | -29.450714 | -10.91 | 0.34 | 0.089 | 1.27/1.42 |  |
| WFI07 12231 | 266.822662 | -29.473020 | -11.73 | 0.20 | 0.113 | 1.22/1.19 |  |
| WFI07 15555 | 266.747113 | -29.425705 | -11.22 | 0.24 | 0.115 | 1.21/1.29 |  |
| WFI07 11973 | 266.818979 | -29.366489 | -11.83 | 0.36 | 0.146 | 1.45/1.43 |  |
| WFI07 16196 | 266.792351 | -29.349549 | -10.98 | 0.23 | 0.153 | 1.28/1.30 |  |
| WFI07 17388 | 266.788938 | -29.443650 | -11.09 | 0.17 | 0.161 | 1.18/1.22 |  |
| WFI07 16170 | 266.875897 | -29.416545 | -10.64 | 0.28 | 0.189 | 1.35/1.35 |  |
| WFI07 9131 | 266.762407 | -29.426495 | -12.81 | 0.20 | 0.197 | 1.22/1.24 |  |
| WFI07 9520 | 266.753452 | -29.452473 | -12.64 | 0.26 | 0.199 | 1.32/1.27 |  |
| WFI07 12115 | 266.836354 | -29.465181 | -12.09 | 0.34 | 0.241 | 1.48/1.48 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI07 6938 | 266.892343 | -29.396555 | -12.37 | 0.21 | 0.283 | 1.24/1.25 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI07 13618 | 266.771076 | -29.420705 | -11.90 | 0.13 | 0.431 | 1.10/1.16 | within 5% of the cut |
| WFI07 9265 | 266.780475 | -29.433051 | -12.81 | 0.21 | 0.444 | 1.18/1.26 | within 5% of the cut |
| WFI08 21380 | 266.868785 | -29.265956 | -9.98 | 0.24 | 0.075 | 1.22/1.29 |  |
| WFI08 3747 | 266.861574 | -29.262655 | -12.76 | 0.56 | 0.091 | 1.50/1.73 |  |
| WFI08 18453 | 266.955829 | -29.314410 | -11.47 | 0.37 | 0.098 | 1.39/1.42 |  |
| WFI08 21716 | 266.900484 | -29.341254 | -11.08 | 0.18 | 0.110 | 1.18/1.20 |  |
| WFI08 14663 | 266.907080 | -29.295639 | -12.11 | 0.24 | 0.139 | 1.24/1.30 |  |
| WFI08 19242 | 266.935183 | -29.294442 | -11.25 | 0.27 | 0.148 | 1.24/1.30 |  |
| WFI08 20467 | 266.934757 | -29.247833 | -10.07 | 0.49 | 0.166 | 1.44/1.66 |  |
| WFI08 9881 | 266.913316 | -29.314118 | -13.41 | 0.40 | 0.168 | 1.43/1.49 |  |
| WFI08 22161 | 266.855727 | -29.325006 | -10.76 | 0.34 | 0.195 | 1.39/1.40 |  |
| WFI08 11203 | 266.893332 | -29.244909 | -10.99 | 0.47 | 0.227 | 1.60/1.65 |  |
| WFI08 17354 | 266.883913 | -29.247297 | -10.13 | 0.13 | 0.274 | 1.19/1.15 |  |
| WFI08 14182 | 266.963429 | -29.263982 | -11.74 | 0.20 | 0.276 | 1.27/1.26 | fails one interleaved half |
| WFI08 13200 | 266.873345 | -29.330537 | -12.06 | 0.28 | 0.276 | 1.35/1.37 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI09 18510 | 267.006264 | -29.133190 | -11.70 | 0.46 | 0.058 | 1.60/1.55 |  |
| WFI09 16705 | 266.961106 | -29.145795 | -11.07 | 0.28 | 0.067 | 1.28/1.34 |  |
| WFI09 11272 | 266.970612 | -29.184851 | -12.81 | 0.43 | 0.089 | 1.43/1.56 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI09 20570 | 266.919921 | -29.180614 | -10.44 | 0.27 | 0.090 | 1.32/1.31 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI09 18439 | 266.956992 | -29.154248 | -11.31 | 0.23 | 0.119 | 1.29/1.28 |  |
| WFI09 19290 | 266.963337 | -29.125457 | -10.57 | 0.25 | 0.139 | 1.21/1.27 |  |
| WFI09 20408 | 266.970841 | -29.162570 | -10.99 | 0.21 | 0.166 | 1.20/1.23 |  |
| WFI09 12008 | 266.992827 | -29.155102 | -12.47 | 0.21 | 0.298 | 1.29/1.26 | Gaia DR3 source within 1″; Gaia DR4 NON_VARIABLE |
| WFI09 8569 | 267.039008 | -29.200071 | -13.36 | 0.21 | 0.328 | 1.24/1.29 | Gaia DR3 source within 1″; Gaia DR4 NON_VARIABLE |
| WFI09 20247 | 267.016112 | -29.170602 | -11.37 | 0.21 | 0.374 | 1.25/1.39 | neighbour test not run (no bright L4 neighbour within 2″); marginal pixel ratio |
| WFI10 17687 | 266.544519 | -29.143505 | -12.09 | 0.38 | 0.105 | 1.40/1.46 |  |
| WFI10 19367 | 266.509222 | -29.129907 | -11.31 | 0.35 | 0.123 | 1.29/1.42 |  |
| WFI10 22301 | 266.501485 | -29.151828 | -11.02 | 0.25 | 0.124 | 1.17/1.30 | marginal pixel ratio |
| WFI10 21305 | 266.504833 | -29.091908 | -11.07 | 0.13 | 0.185 | 1.18/1.16 |  |
| WFI10 20574 | 266.532648 | -29.157819 | -11.85 | 0.12 | 0.198 | 1.18/1.16 |  |
| WFI10 21599 | 266.532431 | -29.129843 | -11.47 | 0.15 | 0.206 | 1.17/1.20 |  |
| WFI10 15745 | 266.444837 | -29.078369 | -10.92 | 0.66 | 0.259 | 1.97/1.93 | fails one interleaved half |
| WFI11 29331 | 266.537111 | -29.057178 | -10.67 | 0.20 | 0.220 | 1.29/1.28 | fails one interleaved half |
| WFI11 29950 | 266.512513 | -29.042476 | -10.47 | 0.15 | 0.271 | 1.13/1.20 | fails one interleaved half |
| WFI11 28913 | 266.548289 | -28.933098 | -11.18 | 0.14 | 0.286 | 1.16/1.17 |  |
| WFI11 26011 | 266.548707 | -28.938525 | -11.43 | 0.49 | 0.329 | 1.66/1.58 | fails one interleaved half |
| WFI12 25147 | 266.624226 | -28.868125 | -10.86 | 0.32 | 0.100 | 1.37/1.35 |  |
| WFI12 2972 | 266.670388 | -28.932247 | -13.24 | 0.46 | 0.123 | 1.49/1.65 |  |
| WFI12 27303 | 266.641181 | -28.919440 | -10.44 | 0.20 | 0.136 | 1.23/1.23 |  |
| WFI12 25490 | 266.585424 | -28.879843 | -11.23 | 0.25 | 0.210 | 1.30/1.31 |  |
| WFI12 23580 | 266.634492 | -28.879149 | -11.07 | 0.25 | 0.230 | 1.34/1.28 | fails one interleaved half |
| WFI12 31297 | 266.631434 | -28.917885 | -9.90 | 0.26 | 0.312 | 1.20/1.31 | marginal pixel ratio |
| WFI12 26171 | 266.613022 | -28.898322 | -10.53 | 0.14 | 0.329 | 1.12/1.16 |  |
| WFI12 28109 | 266.620580 | -28.844621 | -10.59 | 0.16 | 0.337 | 1.15/1.18 | fails one interleaved half |
| WFI13 19582 | 266.247006 | -29.102900 | -11.90 | 0.26 | 0.165 | 1.26/1.28 |  |
| WFI13 28546 | 266.255394 | -29.098267 | -11.29 | 0.19 | 0.189 | 1.16/1.22 |  |
| WFI13 28180 | 266.296488 | -29.081118 | -11.81 | 0.28 | 0.222 | 1.25/1.37 | marginal pixel ratio |
| WFI13 10438 | 266.346441 | -29.140044 | -13.26 | 0.48 | 0.232 | 1.73/1.66 | fails one interleaved half |
| WFI13 13561 | 266.393147 | -29.073776 | -11.71 | 0.12 | 0.474 | 1.11/1.16 | within 5% of the cut; SIMBAD: [MES2015] 1330 |
| WFI14 12678 | 266.448450 | -29.016008 | -11.75 | 0.57 | 0.087 | 1.78/1.77 |  |
| WFI14 19001 | 266.484058 | -28.936251 | -12.40 | 0.48 | 0.093 | 1.41/1.65 |  |
| WFI14 30948 | 266.387903 | -28.912926 | -9.63 | 0.27 | 0.140 | 1.36/1.37 |  |
| WFI15 30364 | 266.447341 | -28.827345 | -10.38 | 0.24 | 0.210 | 1.23/1.27 |  |
| WFI15 16423 | 266.439234 | -28.832227 | -11.49 | 0.17 | 0.215 | 1.22/1.19 |  |
| WFI15 25911 | 266.458657 | -28.836093 | -11.06 | 0.24 | 0.276 | 1.29/1.25 |  |
| WFI15 29336 | 266.458018 | -28.862196 | -10.88 | 0.15 | 0.280 | 1.17/1.18 |  |
| WFI15 13756 | 266.546418 | -28.871076 | -12.88 | 0.29 | 0.339 | 1.35/1.37 | fails one interleaved half |
| WFI15 28045 | 266.465989 | -28.794865 | -10.38 | 0.19 | 0.383 | 1.21/1.20 | within 5% of the cut |
| WFI16 9351 | 266.134918 | -28.994952 | -12.34 | 0.46 | 0.064 | 1.61/1.58 |  |
| WFI16 22386 | 266.134941 | -29.090330 | -12.27 | 0.32 | 0.072 | 1.41/1.37 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI16 19508 | 266.123453 | -29.075553 | -12.32 | 0.23 | 0.096 | 1.33/1.32 |  |
| WFI16 27280 | 266.186304 | -29.117815 | -10.85 | 0.28 | 0.096 | 1.22/1.32 |  |
| WFI16 26593 | 266.154629 | -29.002454 | -10.89 | 0.23 | 0.121 | 1.21/1.26 |  |
| WFI16 23182 | 266.180425 | -29.072532 | -12.01 | 0.38 | 0.124 | 1.30/1.51 | marginal pixel ratio |
| WFI16 21910 | 266.168020 | -29.015753 | -11.56 | 0.39 | 0.163 | 1.36/1.51 |  |
| WFI16 30234 | 266.118467 | -29.047462 | -10.45 | 0.16 | 0.168 | 1.10/1.18 | marginal pixel ratio |
| WFI16 21472 | 266.124172 | -29.072818 | -12.49 | 0.18 | 0.207 | 1.24/1.20 | neighbour test not run (no bright L4 neighbour within 2″) |
| WFI16 27233 | 266.142245 | -29.001707 | -10.77 | 0.20 | 0.234 | 1.24/1.24 |  |
| WFI16 23154 | 266.205983 | -29.077939 | -11.90 | 0.12 | 0.234 | 1.19/1.21 |  |
| WFI16 18357 | 266.104922 | -29.072427 | -12.38 | 0.22 | 0.256 | 1.28/1.25 | fails one interleaved half |
| WFI16 22534 | 266.102742 | -29.068445 | -11.95 | 0.14 | 0.263 | 1.21/1.18 |  |
| WFI16 20134 | 266.179081 | -29.131605 | -11.44 | 0.52 | 0.336 | 1.47/1.68 | fails one interleaved half |
| WFI17 510 | 266.209809 | -28.903806 | -10.71 | 0.19 | 0.111 | 1.23/1.22 |  |
| WFI17 12000 | 266.223431 | -28.961375 | -11.05 | 0.17 | 0.117 | 1.20/1.19 |  |
| WFI17 20636 | 266.234205 | -28.982306 | -11.56 | 0.20 | 0.135 | 1.29/1.26 |  |
| WFI17 13449 | 266.269670 | -28.973658 | -11.91 | 0.37 | 0.145 | 1.52/1.53 |  |
| WFI17 21178 | 266.218458 | -28.963397 | -10.04 | 0.11 | 0.232 | 1.16/1.12 |  |
| WFI17 12810 | 266.245645 | -28.942985 | -10.24 | 0.15 | 0.255 | 1.29/1.22 |  |
| WFI17 8170 | 266.211526 | -28.948929 | -10.94 | 0.12 | 0.273 | 1.14/1.12 |  |
| WFI17 4616 | 266.199380 | -28.964366 | -11.68 | 0.19 | 0.277 | 1.20/1.27 |  |
| WFI17 18510 | 266.309896 | -28.941017 | -11.00 | 0.09 | 0.342 | 1.10/1.11 |  |
| WFI17 574 | 266.246170 | -28.903371 | -11.56 | 0.09 | 0.365 | 1.13/1.11 |  |
| WFI17 22262 | 266.265089 | -29.007604 | -11.99 | 0.30 | 0.370 | 1.25/1.34 | fails one interleaved half |
| WFI17 5622 | 266.225283 | -28.897073 | -8.33 | 0.21 | 0.446 | 1.28/1.27 | fails one interleaved half; SIMBAD: SPICY 61331 |
| WFI18 18576 | 266.352179 | -28.887078 | -9.24 | 0.33 | 0.068 | 1.47/1.43 |  |
| WFI18 17323 | 266.331725 | -28.789185 | -10.62 | 0.32 | 0.090 | 1.31/1.40 |  |
| WFI18 12346 | 266.338404 | -28.862911 | -10.42 | 0.19 | 0.112 | 1.16/1.20 |  |
| WFI18 15881 | 266.293664 | -28.788550 | -10.95 | 0.21 | 0.126 | 1.28/1.23 |  |
| WFI18 3709 | 266.250309 | -28.854403 | -11.70 | 0.13 | 0.129 | 1.14/1.17 |  |
| WFI18 15342 | 266.312971 | -28.838691 | -10.64 | 0.13 | 0.224 | 1.19/1.18 |  |
| WFI18 2481 | 266.250578 | -28.845851 | -12.48 | 0.19 | 0.318 | 1.20/1.22 | fails one interleaved half |
| WFI18 16105 | 266.357136 | -28.859766 | -9.59 | 0.14 | 0.378 | 1.14/1.15 |  |

### Lower-confidence passes (61, not claimed)
| star | RA (°) | Dec (°) | Δ (5–95%) | η | reason |
|---|---|---|---|---|---|
| WFI06 14075 | 266.904184 | -29.076607 | 0.36 | 0.102 | visual: crowded, neighbour light on target |
| WFI06 17014 | 266.925045 | -29.110553 | 0.25 | 0.149 | visual: detector glow / background gradient |
| WFI06 13633 | 266.905756 | -29.021396 | 0.23 | 0.261 | dither |
| WFI07 9887 | 266.829099 | -29.444499 | 0.29 | 0.100 | dither |
| WFI07 9905 | 266.820553 | -29.385046 | 0.23 | 0.201 | dither |
| WFI07 11161 | 266.750336 | -29.417031 | 0.30 | 0.271 | untested neighbour > 3x brighter within 2 arcsec |
| WFI07 10326 | 266.783452 | -29.433978 | 0.24 | 0.406 | dither |
| WFI08 23605 | 266.899628 | -29.289719 | 0.25 | 0.082 | visual: noisy background |
| WFI08 15282 | 266.991356 | -29.285431 | 0.23 | 0.087 | edge 14 px |
| WFI08 16935 | 266.900775 | -29.236407 | 0.51 | 0.102 | dither |
| WFI08 13578 | 266.860999 | -29.238380 | 0.19 | 0.119 | edge 2 px; visual: stamp truncated at detector edge (stamp metrics) |
| WFI08 13066 | 266.939763 | -29.322790 | 0.49 | 0.127 | dither |
| WFI08 17997 | 266.954978 | -29.250925 | 0.13 | 0.173 | pixel test fails at r = 2 px only |
| WFI08 14632 | 266.899435 | -29.258289 | 0.21 | 0.186 | dither |
| WFI08 22664 | 266.976424 | -29.289989 | 0.25 | 0.188 | dither |
| WFI08 19037 | 266.850435 | -29.282289 | 0.19 | 0.216 | visual: noisy background |
| WFI09 5532 | 266.979099 | -29.127407 | 0.35 | 0.085 | dither |
| WFI09 13859 | 267.051833 | -29.190952 | 0.32 | 0.119 | dither |
| WFI09 16527 | 266.939778 | -29.142364 | 0.25 | 0.155 | untested neighbour > 3x brighter within 2 arcsec |
| WFI09 7820 | 267.014483 | -29.156333 | 0.21 | 0.298 | saturated in 35 of 35 exposures; Gaia DR4 scores non-variable (0.029, 298 obs) (post-review demotion) |
| WFI09 17949 | 267.036654 | -29.158269 | 0.16 | 0.368 | pixel test fails at r = 2 px only |
| WFI10 26122 | 266.456482 | -29.114189 | 0.14 | 0.273 | untested neighbour > 3x brighter within 2 arcsec |
| WFI11 20359 | 266.514857 | -29.005499 | 0.42 | 0.047 | dither |
| WFI11 20211 | 266.500741 | -28.983696 | 0.53 | 0.097 | dither |
| WFI11 2842 | 266.505598 | -28.976836 | 0.37 | 0.118 | saturated in 23 of 35 exposures (the plateau); Gaia DR4 scores non-variable (0.0006, 75 obs) (post-review demotion) |
| WFI11 27242 | 266.562426 | -28.948782 | 0.26 | 0.126 | untested neighbour > 3x brighter within 2 arcsec |
| WFI11 25417 | 266.473686 | -29.014065 | 0.38 | 0.153 | visual: diffuse background gradient/glow in lower part of stamp (band along bottom edge); dither |
| WFI11 32216 | 266.521685 | -29.017518 | 0.12 | 0.222 | untested neighbour > 3x brighter within 2 arcsec |
| WFI11 19390 | 266.544342 | -29.027997 | 0.14 | 0.388 | near cut + split half + marginal pixel |
| WFI12 29606 | 266.684489 | -28.921156 | 0.42 | 0.077 | dither |
| WFI12 28149 | 266.679800 | -28.922635 | 0.46 | 0.111 | dither |
| WFI12 28282 | 266.663621 | -28.959027 | 0.33 | 0.111 | dither |
| WFI12 16305 | 266.694719 | -28.930271 | 0.31 | 0.163 | edge 12 px |
| WFI12 8527 | 266.643551 | -28.855165 | 0.46 | 0.222 | dither |
| WFI12 25754 | 266.623291 | -28.953736 | 0.49 | 0.260 | edge 14 px |
| WFI12 30346 | 266.652085 | -28.949941 | 0.43 | 0.299 | dither |
| WFI13 31876 | 266.293412 | -29.092592 | 0.17 | 0.111 | untested neighbour > 3x brighter within 2 arcsec |
| WFI13 4497 | 266.321962 | -29.127742 | 0.43 | 0.191 | dither |
| WFI13 13017 | 266.265976 | -29.055430 | 0.22 | 0.252 | dither |
| WFI13 31048 | 266.249207 | -29.082769 | 0.15 | 0.298 | pixel test fails at r = 2 px only; visual: red + not on any visible source in either stamp (only a brighter star ~4 px away) |
| WFI13 23639 | 266.386577 | -29.072306 | 0.14 | 0.357 | dither |
| WFI14 4925 | 266.385878 | -28.897686 | 0.17 | 0.444 | near cut + split half + marginal pixel |
| WFI15 27515 | 266.470604 | -28.799366 | 0.27 | 0.124 | visual: red + on blank sky; no clear source at position (brighter neighbour ~3 px above) |
| WFI15 10100 | 266.521013 | -28.819036 | 0.21 | 0.214 | pixel test fails at r = 2 px only; dither |
| WFI15 32708 | 266.472225 | -28.774163 | 0.31 | 0.242 | dither |
| WFI15 21139 | 266.514450 | -28.857716 | 0.27 | 0.277 | dither |
| WFI15 15399 | 266.454095 | -28.850385 | 0.36 | 0.331 | pixel test fails at r = 2 px only; dither |
| WFI15 11629 | 266.428717 | -28.879141 | 0.15 | 0.379 | pixel test fails at r = 2 px only |
| WFI16 24771 | 266.150641 | -28.997289 | 0.21 | 0.120 | pixel test fails at r = 2 px only |
| WFI16 26035 | 266.169063 | -29.097938 | 0.52 | 0.142 | pixel test fails at r = 2 px only; dither |
| WFI16 8613 | 266.169649 | -29.080664 | 0.42 | 0.152 | dither |
| WFI16 16420 | 266.091961 | -29.076399 | 0.41 | 0.290 | pixel test fails at r = 3 px only; visual: red + off source on the wing of a much brighter neighbour ~2-3 px right |
| WFI17 20810 | 266.279463 | -28.952740 | 0.26 | 0.183 | dither |
| WFI17 23331 | 266.303769 | -28.907072 | 0.35 | 0.239 | dropouts (missing groups 7,9; dither not tested (< 4 dither pairs)) |
| WFI17 23681 | 266.160588 | -28.942850 | 0.28 | 0.373 | dither |
| WFI18 19943 | 266.316904 | -28.810762 | 0.40 | 0.091 | dither |
| WFI18 20464 | 266.329495 | -28.857640 | 0.24 | 0.115 | visual: red + not on any visible source in either stamp (flat empty field) |
| WFI18 11110 | 266.242944 | -28.842522 | 0.09 | 0.160 | untested neighbour > 3x brighter within 2 arcsec |
| WFI18 20661 | 266.275752 | -28.778024 | 0.22 | 0.238 | edge 12 px |
| WFI18 15483 | 266.336629 | -28.781538 | 0.23 | 0.426 | dither |
| WFI18 19069 | 266.378889 | -28.856255 | 0.26 | 0.449 | dither |

### Known or removed passes (19, not claimed)
| star | tier | reason |
|---|---|---|
| WFI07 4498 | known | in-field catalogued variable recovered blind (OGLE-BLG-ECL-105022, P = 0.373 d) |
| WFI07 16955 | known | already on Skydex: roman-program-1054-bulge-new-variable-candidates (0.016") |
| WFI08 6471 | known | in-field catalogued variable recovered blind (OGLE-BLG-ECL-106499, P = 0.527 d) |
| WFI09 1993 | known | in-field catalogued variable recovered blind (Gaia DR3 4057267484972673536, P = 0.306 d) |
| WFI09 3406 | known | Gaia DR4 4057267695458877440 phot_variable_flag VARIABLE / vari tables |
| WFI10 20678 | known | already on Skydex: roman-short-occultation-dip-search-limits (0.014") |
| WFI11 221 | known | in-field catalogued variable recovered blind (OGLE-BLG-ECL-099891, P = 0.275 d) |
| WFI11 4966 | known | Gaia DR4 4057466088556219392 phot_variable_flag VARIABLE / vari tables |
| WFI11 5071 | known | Gaia DR4 4057476121591319552 phot_variable_flag VARIABLE / vari tables |
| WFI11 18387 | known | already on Skydex: roman-short-occultation-dip-search-limits (0.008") |
| WFI12 2787 | known | in-field catalogued variable recovered blind (OGLE-BLG-ECL-101453, P = 0.275 d) |
| WFI12 6194 | known | Gaia DR4 4057477702142126080 phot_variable_flag VARIABLE / vari tables |
| WFI14 1425 | known | VVV variable list (ESO VVV_VAR_V2): VVV J174527.07-285444.94 |
| WFI14 5313 | known | already on Skydex: roman-program-1054-bulge-rr-lyrae-search (0.02") |
| WFI15 1142 | known | already on Skydex: roman-program-1054-bulge-cepheid-feasibility-limits (0.01"); already on Skydex: roman-program-1054-bulge-rr-lyrae-search (0.01") |
| WFI15 6160 | known | already on Skydex: roman-program-1054-bulge-new-variable-candidates (0.018") |
| WFI15 21193 | known | already on Skydex: roman-program-1054-bulge-eclipsing-binary-template-search (0.013"); already on Skydex: roman-program-1054-bulge-eclipsing-binary-template-search (0.014") |
| WFI16 23366 | removed | pixel test fails at both radii |
| WFI18 1366 | known | already on Skydex: roman-wfi-bulge-lmc-nir-variables (0.04") |

## Inferred
Nothing physical is claimed for any single star: a 5-hour window cannot pin down periods longer than about 10 hours or separate eclipsing binaries from pulsators. 2 claimed stars have SIMBAD entries that are not variable-star listings (WFI13 13561 ([MES2015] 1330) and WFI17 5622 (SPICY 61331)); SPICY is a catalogue of Spitzer young-stellar-object candidates, so that star may be a young star.

## Confidence
**Computed:** the group-shuffle control predicts about 18.6 false positives among the 193 passes (with a heavy tail), so most passes are expected to be real. The 113 claimed are those that survive every vetting test; how many chance passes fall among them cannot be computed, because the vetting tests were not run on shuffled data. **Judgment:** that each is a single star rather than a blend in this extremely crowded field, the visual inspection, and the post-review demotion rules.

## Left out
- **61 weaker passes, not claimed:** listed above and in `candidates.csv` (tier `lower-confidence`): edge, missing visit groups, untested bright neighbour, dither repeat, pixel test failed at one radius, near-cut combination, visual inspection.
- **Known, not claimed (18):** five recovered eclipsing binaries; Gaia DR4 variables WFI09 3406, WFI11 4966, WFI11 5071, WFI12 6194; VVV variable WFI14 1425; and passes already in other Skydex entries: WFI07 16955 (roman-program-1054-bulge-new-variable-candidates); WFI08 6471 (roman-program-1054-bulge-eclipsing-binary-template-search); WFI09 3406 (roman-program-1054-bulge-cepheid-feasibility-limits, roman-program-1054-bulge-rr-lyrae-search); WFI10 20678 (roman-short-occultation-dip-search-limits); WFI11 18387 (roman-short-occultation-dip-search-limits); WFI11 5071 (roman-program-1054-bulge-new-variable-candidates); WFI14 5313 (roman-program-1054-bulge-rr-lyrae-search); WFI15 1142 (roman-program-1054-bulge-cepheid-feasibility-limits, roman-program-1054-bulge-rr-lyrae-search); WFI15 21193 (roman-program-1054-bulge-eclipsing-binary-template-search); WFI15 6160 (roman-program-1054-bulge-new-variable-candidates); WFI18 1366 (roman-wfi-bulge-lmc-nir-variables); WFI08 6471, WFI09 3406 and WFI11 5071 are also in the categories above, so each known pass is counted once in the total of 18. WFI18 1366 is one of the stars in roman-wfi-bulge-lmc-nir-variables, an entry by another submitter.
- **Removed:** WFI16 23366 (pixel test fails at both radii).
- **Post-review demotions (made after seeing the results):** WFI09 7820 (saturated in 35 of 35 exposures; Gaia DR4 variability score 0.029 from 298 observations) and WFI11 2842 (saturated in 23 of 35; its plateau is the saturated part; DR4 score 0.0006 from 75 observations) moved to lower-confidence after the adversarial review (`SKEPTIC_REVIEW_wfi06-18.md`).
- **Skydex duplicate check rerun on 2026-12-18 against the then-current Skydex main:** strong candidate WFI15 21193 and lower-confidence WFI07 16955 and WFI15 6160 now appear in entries by other submitters posted after our first check (roman-program-1054-bulge-eclipsing-binary-template-search and roman-program-1054-bulge-new-variable-candidates); all three moved to known and are not claimed.
- **Saturation among the claimed stars:** WFI08 9881 is saturated in 11 exposures and WFI13 10438 in 3; both still pass the pixel test.
- **Per-star cautions:** WFI09 8569 is Gaia DR4 NON_VARIABLE (score 0.0004, 121 observations), in tension with the Roman variability; the nearest Gaia source to WFI09 12008 is 0.83″ away, probably a neighbour; WFI12 31297 leaves an offset residual in the difference stamp (possible blend); WFI16 26593, WFI17 20636 and WFI16 23154 are anticorrelated with a neighbour.
- **Missed known binaries:** WFI08 3436 (η 1.58) and WFI08 11642 (η 1.91) are catalogued eclipsing binaries on these detectors that the search did not pass.
- **Not done:** VVV light curves and periods; the pixel test on non-variable stars; the Contreras Ramos et al. 2018 Galactic-centre RR Lyrae list and OGLE long-period variables were not checked. An adversarial review was done (`SKEPTIC_REVIEW_wfi06-18.md`, pass with changes, all applied).

## Open questions
- What are the periods? VVV (2010–2019) light curves exist for many of these stars.
- Which of the large-amplitude candidates are eclipsing binaries? A second Roman night would show repeating dips.

## Reproduce
Run `python3 findings/code/roman-1054-bulge-ir-variables-wfi06-18/recompute.py` from the repository root (numpy + pandas). It recomputes each claimed candidate's amplitude, η and per-star group shuffles from `lightcurves.csv`. The field-wide controls (every star on 13 detectors) and the pixel check need the public Roman data and the project's pipeline: the scripts are attached, and the inputs are listed above.

## Corrections
- 2026-12-15: first version.
