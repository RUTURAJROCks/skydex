---
id: v2363-cyg-eclipse-timing-shift
name: "V2363 Cyg (KIC 12305537): eclipses of a 0.36-day contact binary now arrive about 70 minutes late"
short_description: "A star pair's eclipses drifted 73 minutes off schedule after 2013; new data fill the 2013–2019 gap"
claim: "The eclipses of the short-period (0.361815 d) eclipsing binary V2363 Cyg = KIC 12305537 = TIC 406951407 arrive up to 73 minutes later than the Kepler (2009–2013) ephemeris predicts. Eclipse times measured from SuperWASP, Kepler, ASAS-SN, ZTF, TESS and published ground minima (53 epochs, 2002–2025) show O−C flat to ±2 min from 2007 through 2013, a rise of about +8.5 min per year from about 2013.5, a maximum of +72 to +73 min in 2022–23, and a decline to +57 min in 2025. Annual sampling through the 2013–2019 gap fixes the cycle count. A model with abrupt period changes fits best; a light-travel-time orbit is worse by ΔBIC ≈ 32 and unconstrained (P3 ≳ 18 yr); steady period change and a sinusoid are rejected. The eclipse signal is centred on the target in TESS pixels, so a blended neighbour is not the cause. The cause is undetermined. The system was previously proposed to have a third body (Inácio et al. 2024, P3 = 2044 d); that solution corresponds to a timing signal of about 0.5 s and does not explain this shift."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
moving: false
known_host: true
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-14"
viewer: data-plot

coords:
  ra_deg: 290.284751
  dec_deg: 51.033528
  epoch_mjd: 61023.0

identifiers:
  - "V2363 Cyg"
  - "KIC 12305537"
  - "TIC 406951407"
  - "Gaia DR4 2133175393951494272 (G 11.85, BP−RP 0.97, parallax 1.653 ± 0.031 mas)"

images:
  figure: findings/assets/v2363-cyg-eclipse-timing-shift/oc.webp
  figure_caption: "Eclipse-time residuals (O−C) against the Kepler ephemeris, 2002–2025, with the fitted models; lower panel shows residuals of the two best models"
  cutouts:
    - src: findings/assets/v2363-cyg-eclipse-timing-shift/blend_pixels.webp
      label: "TESS S14 and S82 pixel test: the eclipse signal is centred on the target within 0.6–1.8″ (blend_pixels)"

summary_rows:
  - label: timing shift
    value: "O−C flat to ±2 min 2007–2013, then rises to +72–73 min (2022–23), +57 min in 2025"
    dim: "against BJD_TDB 2454953.653484 + 0.361815 E (Kepler); 53 epochs from 7 data sources"
  - label: rate
    value: "about +8.5 min per year from 2013.5 (ΔP/P ≈ +1.6 × 10⁻⁵)"
    dim: "piecewise-linear fit, breaks at 2013.5, 2021.9 and 2023.8"
  - label: models (BIC)
    value: "abrupt period changes best; light-travel-time orbit ΔBIC ≈ 32; sinusoid 81; quadratic 188; linear 195"
    dim: "jitter terms per data type; ranking unchanged without the 2002 or 2025 points"
  - label: source of the signal
    value: "eclipses centred on the target in TESS pixels (0.6–1.8″); one pixel gives the same timing as the full aperture"
    dim: "TESS S14 and S82; the ring of pixels outside the target shows no 0.36-d signal"
  - label: known before
    value: "known variable V2363 Cyg; third-body candidate in Inácio et al. 2024 (P3 = 2044 d)"
    dim: "that solution implies a timing amplitude of about 0.5 s (see Inferred); no paper reports the 73-min shift"

viewer_data:
  export_pill: "V2363 Cyg · eclipse times 73 min late since 2013"
  plot:
    mode: time
    x_label: "Year"
    y_label: "O−C (minutes) vs Kepler ephemeris, P = 0.361815 d"
    y_ref: 0.0
    legend_pos: bottom-right
    series:
    - label: "Kepler (100-day blocks) (15)"
      color: "#2563eb"
      style: points
      points:
      - [2009.471, 0.54, 0.02]
      - [2009.738, 0.27, 0.04]
      - [2010.008, 0.20, 0.03]
      - [2010.281, 0.60, 0.03]
      - [2010.558, 0.42, 0.02]
      - [2010.830, 0.10, 0.03]
      - [2011.120, -0.66, 0.02]
      - [2011.376, -0.92, 0.03]
      - [2011.649, -0.79, 0.04]
      - [2011.922, -1.16, 0.02]
      - [2012.208, -0.68, 0.05]
      - [2012.461, -0.25, 0.03]
      - [2012.737, -0.18, 0.02]
      - [2013.006, 0.83, 0.05]
      - [2013.251, 1.89, 0.06]
    - label: "TESS sectors (SPOC/QLP) (13)"
      color: "#dc2626"
      style: points
      points:
      - [2019.581, 53.19, 0.02]
      - [2019.644, 50.81, 0.19]
      - [2022.486, 72.50, 0.04]
      - [2022.557, 72.71, 0.02]
      - [2022.635, 72.51, 0.03]
      - [2022.710, 72.70, 0.03]
      - [2024.044, 70.67, 0.04]
      - [2024.118, 69.99, 0.04]
      - [2024.195, 69.27, 0.02]
      - [2024.502, 66.70, 0.05]
      - [2024.575, 66.80, 0.02]
      - [2024.646, 65.75, 0.02]
      - [2024.716, 65.63, 0.02]
    - label: "ZTF g (yearly) (8)"
      color: "#16a34a"
      style: points
      points:
      - [2018.536, 42.49, 0.59]
      - [2019.607, 53.50, 0.94]
      - [2020.674, 63.80, 0.88]
      - [2021.428, 68.58, 1.10]
      - [2022.487, 71.22, 0.99]
      - [2023.618, 73.45, 0.98]
      - [2024.527, 68.40, 0.89]
      - [2025.493, 56.88, 1.30]
    - label: "ASAS-SN V (yearly) (4)"
      color: "#9333ea"
      style: points
      points:
      - [2014.624, 9.86, 2.45]
      - [2015.438, 14.06, 2.04]
      - [2016.494, 21.05, 2.27]
      - [2017.488, 30.27, 1.90]
    - label: "SuperWASP (2)"
      color: "#92400e"
      style: points
      points:
      - [2007.486, -1.10, 0.68]
      - [2008.504, -0.10, 0.33]
    - label: "Published ground minima (BAV, OEJV, B.R.N.O.) (11)"
      color: "#111827"
      style: points
      points:
      - [2002.811, 8.66, 2.90]
      - [2010.606, 2.50, 2.90]
      - [2011.307, -0.77, 1.44]
      - [2011.308, -0.84, 1.44]
      - [2014.754, 14.91, 2.90]
      - [2014.754, 13.08, 1.44]
      - [2015.286, 15.10, 0.96]
      - [2018.387, 42.07, 0.56]
      - [2018.387, 43.22, 0.30]
      - [2018.387, 43.29, 0.45]
      - [2023.411, 72.12, 0.98]

reproduce:
  command: "python3 findings/code/v2363-cyg-eclipse-timing-shift/fetch_lightcurves.py && python3 findings/code/v2363-cyg-eclipse-timing-shift/kepler_template.py && python3 findings/code/v2363-cyg-eclipse-timing-shift/measure.py && python3 findings/code/v2363-cyg-eclipse-timing-shift/fit_final.py"
  files:
    - path: findings/code/v2363-cyg-eclipse-timing-shift/oc_table.csv
      label: "All 53 timing epochs (source, band, year, points, O−C, error)"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/oc_all.csv
      label: "Timing epochs with BTJD, cycle number and fit flags"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/oc_fitset.csv
      label: "The set used in the model fits"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/model_comparison.csv
      label: "BIC comparison of linear, quadratic, cubic, sine, piecewise-linear and light-travel-time models"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/model_comparison_no2002.csv
      label: "Same, without the 2002 minimum"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/model_comparison_no2025.csv
      label: "Same, without the 2025 ZTF season"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/fetch_lightcurves.py
      label: "Fetches the Kepler EB-archive and TESS SPOC light curves"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/get_qlp.py
      label: "TESS QLP light curves (S15, S74, S75)"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/get_ztf.py
      label: "ZTF light curve from IRSA"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/common.py
      label: "Shared ephemeris, time conversion and template code"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/kepler_template.py
      label: "Builds the whole-orbit Kepler light-curve template"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/measure.py
      label: "Measures template time shifts for every Kepler block, TESS sector and survey season"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/asassn_fix.py
      label: "ASAS-SN HJD(UTC) to BJD(TDB) correction"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/minima_only.py
      label: "Cross-check using minima only, not the whole orbit"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/models.py
      label: "Model definitions"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/fit_final.py
      label: "Model fits with jitter terms and BIC"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/ltte_profile.py
      label: "Light-travel-time fit profiled over the third-body period"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/ltte_profile.csv
      label: "Output of ltte_profile.py"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/blend.py
      label: "TESS pixel test: single pixel, 3×3, SPOC aperture and outer ring"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/blend_results.csv
      label: "Output of blend.py"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/tesscut.py
      label: "TESScut pixel cutouts for blend.py"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/physics.py
      label: "Applegate-mechanism energy check"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/inacio_units.py
      label: "Unit check of the Inácio et al. 2024 third-body solution against Conroy et al. 2014"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/figure.py
      label: "O−C figure"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaia.py
      label: "Gaia DR3 queries"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaia2.py
      label: "Gaia DR3 neighbours"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaiadr4.py
      label: "Gaia DR4 source and NSS queries"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaia_epoch.py
      label: "Gaia epoch-photometry attempt (service failed)"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaia_epochs.py
      label: "Gaia eclipsing-binary model epochs (plotted, not fitted)"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/ztf.csv
      label: "ZTF light curve as served by IRSA"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/wasp.csv
      label: "SuperWASP photometry"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/asassn_v.csv
      label: "ASAS-SN V photometry"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/ground_minima_varastro.csv
      label: "Published ground minima from the B.R.N.O./OEJV O−C gateway"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaiadr4_source.csv
      label: "Gaia DR4 source row"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaiadr4_vari_summary.csv
      label: "Gaia DR4 variability summary"
    - path: findings/code/v2363-cyg-eclipse-timing-shift/gaia_neighbours.csv
      label: "Gaia neighbours used in the blend test"
  repo: null
  data_inputs: "Kepler long-cadence light curve from the Villanova Kepler Eclipsing Binary Catalog; TESS SPOC 2-min and QLP light curves and TESScut cutouts from MAST; ZTF DR from IRSA; SuperWASP DR1; ASAS-SN Sky Patrol V; ground minima from the B.R.N.O./OEJV O−C gateway (var2.astro.cz); Gaia DR3/DR4 from the ESA Gaia archive."

credit:
  observed_by: "NASA Kepler; NASA TESS; ZTF; ASAS-SN; SuperWASP; ESA Gaia; amateur observers of BAV, OEJV and B.R.N.O."
  measured_by: "Kepler EB archive, TESS SPOC/QLP, ZTF, ASAS-SN and SuperWASP photometry; published times of minimum"
  found_by: "Ruturaj Bhosale"

data:
  survey: "Kepler; TESS; ZTF; ASAS-SN; SuperWASP; Gaia"
  release: "Kepler EB Catalog; TESS sectors 14, 15, 53–56, 74–76, 80–83; ZTF public releases via IRSA; Gaia DR3 and DR4"
  usage_rules: "Public"

known_check:
  date: "2026-12-14"
  sources: ["SIMBAD (Harvard mirror)", "Conroy et al. 2014 Kepler ETV catalogue (J/AJ/147/45)", "Borkovits et al. 2016 Kepler triples (J/MNRAS/455/4136)", "arXiv:2502.09480 Kepler/TESS timing study", "Inácio et al. 2024, MNRAS 529, 2967, and its online tertiary-candidate catalogue", "Gaia DR3/DR4 NSS tables", "B.R.N.O./OEJV O−C gateway", "Skydex findings"]
  result: "Known variable V2363 Cyg. Conroy et al. 2014 includes it without a third-body flag (canary KIC 2159783 is flagged). Not in Borkovits et al. 2016 or arXiv:2502.09480 (both catalogues return their canaries). Inácio et al. 2024 lists a third-body candidate, P3 = 2044 d, e = 0.71, a sin i = 1.95 au; that solution does not describe a shift of tens of minutes (see Inferred). The ground minima in the B.R.N.O./OEJV gateway already show late eclipses after 2014, but no publication analyses them. No Skydex entry at this position or ID."

reported_to: "not yet"
---

## Evidence
- **A large, well-sampled timing shift.** Each Kepler 100-day block, TESS sector and survey season was timed by shifting a whole-orbit template built from Kepler (not just fitting minima). Against the Kepler ephemeris, O−C is within ±2 min from 2007 to 2013 and then rises steadily: +10 to +15 min in 2014–15 (ASAS-SN, ground minima), +30 in 2017, +42 to +43 in 2018 (ZTF and three ground minima in I, R and V), +53 in 2019 (TESS S14 and ZTF), +72.5 to +72.7 in 2022 (TESS S53–56, ZTF), then +69 to +70 in early 2024, +66 in late 2024 and +57 in 2025 (ZTF, one 41-point season).
- **The cycle count is fixed.** The orbit is 521 min long. Consecutive yearly points differ by at most about 12 min, so there is no ambiguity in which eclipse is which across the 2013–2019 gap between Kepler and TESS.
- **Independent data agree.** Where sources overlap in time they agree within 0.3–1.7 min: ZTF and TESS in 2019, 2022 and 2024, and ground minima and ZTF in 2018. A minima-only timing (`minima_only.py`) reproduces the trend.
- **It is the target.** In TESS S14 and S82 pixel data, the 0.36-day signal is centred on the target within 0.6–1.8″; a single pixel gives the same timing shift as the full aperture (53.2 and 65.8 min), and the ring of pixels around it has no 0.36-day signal (`blend.py`).

## Measured
| quantity | value |
|---|---|
| Binary period (Kepler ephemeris) | 0.361815 d |
| Reference epoch | BJD_TDB 2454953.653484 (BTJD −2046.346516) |
| O−C, Kepler 2009–2013 | −1.2 to +1.9 min |
| O−C, TESS S53–56 (2022) | +72.5 to +72.7 ± 0.04 min |
| O−C, ZTF 2025 | +56.9 ± 1.3 min |
| Rate of rise from about 2013.5 | about +8.5 min yr⁻¹ (ΔP/P ≈ +1.6 × 10⁻⁵) |
| Gaia DR4 | G 11.85, parallax 1.653 ± 0.031 mas (about 605 pc), RUWE 3.7 |
| Gaia DR3 | RUWE 5.5, variability-induced-mover solution |

## Inferred
- **Model ranking** (BIC with jitter terms, `fit_final.py`): abrupt period changes with breaks at 2013.5, 2021.9 and 2023.8 fit best. An eccentric light-travel-time orbit (a third star) is worse by ΔBIC ≈ 32; it is allowed but not constrained: P3 ≳ 18 yr, amplitude ≥ 20 min, mass function ≥ 0.043 M☉, third-star mass ≳ 0.5 M☉. A sinusoid, a steady period change (quadratic) and a linear ephemeris are rejected. The ranking is the same without the 2002 or the 2025 point.
- **Magnetic cycle (Applegate mechanism):** energetically possible for the primary in the thin-shell approximation, marginal for the secondary (`physics.py`).
- **The published third body does not explain this.** Inácio et al. 2024 tabulate a sin i = 1.95 au for this system. Taken in au, that would give an 11.5-min timing amplitude, which the 2014–2025 data do not show. Their tabulated a sin i values look 1440 times too large (minutes vs days): for KIC 4647652, which is in both their paper and Conroy et al. 2014, their 693.7 au divided by 1440 gives a 232-s amplitude against Conroy's 239 ± 9 s, while 693.7 au taken literally would give 3.9 days (`inacio_units.py`). On that reading the published third body changes eclipse times by about 0.5 s, so it neither explains nor is tested by the 73-min shift. This unit reading is our inference from one cross-matched system, not a statement from the authors.
- **Gaia hints of a companion are circumstantial:** high RUWE in DR3 and DR4 and a DR3 variability-induced-mover solution, which can also come from the binary's own variability.

## Confidence
**Computed:** the timing shift (dozens of independent epochs from seven sources agreeing within 1–2 min), the cycle count, the pixel localisation, and the model ranking. **Judgment:** the cause. Abrupt period changes are a description, not a mechanism; a third body is possible but unproven; a magnetic cycle is energetically possible.

## Left out
- **How it was found (disclosed):** the system was the one timing lead kept from a comparison of Kepler and early-TESS ephemerides for about 160 Kepler eclipsing binaries. That ranking had no false-positive control. The follow-up here (filling the gap, models, pixel test) was done after the shift was seen.
- **Not obtained:** Gaia epoch photometry (service errors), ATLAS (needs an account), AAVSO (bot challenge, not bypassed), ASAS-SN g band, TESS S40/S41 (target off the CCD).
- Spot-driven anticorrelated timing of the two eclipses is common in such binaries; this analysis times the whole orbit at once, so it measures the common shift and does not separate primary and secondary.
- Kepler and TESS light curves are not attached (size);  and  rebuild them from public archives.

## Open questions
- Does the timing keep falling after 2025? New minima in 2026–27 would distinguish a long third-body orbit from episodic period changes.
- Radial velocities or high-resolution imaging could detect a third star directly.
- Do the primary and secondary eclipses shift together over 2013–2025?

## Reproduce
Put the attached CSV files in a `data/` folder of a working directory and run from there: `fetch_lightcurves.py` and `get_qlp.py` (light curves into `cache/ktime/` and `data/`), then `kepler_template.py`, `measure.py` (about 35 min), `asassn_fix.py`, `blend.py` (after `tesscut.py`), `ltte_profile.py`, `fit_final.py`, `figure.py`, `physics.py`, `minima_only.py`, `inacio_units.py`. Python with numpy, scipy, pandas, astropy, matplotlib and requests.

## Corrections
- 2026-12-14: first version.
