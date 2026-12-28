---
id: at2022jk-supernova-late-xray-infrared
name: "AT 2022jk"
short_description: "Exploding star from 2022 still shines in X-rays, infrared and red light years later. Awaiting a spectrum to confirm."
claim: >-
  CANDIDATE, awaiting an optical spectrum. The unclassified supernova candidate AT 2022jk (Gaia, January 2022), 6.8 arcsec
  from the nucleus of ESO 253-G005 (z = 0.0144), coincides with an X-ray source seen by Einstein Probe about 1,000 days
  later (about 2.6e-14 erg/s/cm2 at 0.2-2.3 keV, absent from the eRASS:3 catalogue) and with a 4.6 micron brightening that
  began by 2023 and reached 43 ± 4% of the galaxy's light in February 2024. It was still visible in September and October 2025
  (r = 20.7, r - i = -1.2). The data favour a supernova running into dense gas shed by its star; no spectrum exists.
claim_type: link
status: candidate
kind: interacting supernova candidate (unclassified transient)
uat:
  - Supernovae
  - Circumstellar matter
  - X-ray transient sources
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/at2022jk-supernova-late-xray-infrared/figure.webp"
  figure_caption: "Circle: AT 2022jk. Plus: galaxy centre. Cross: unrelated X-ray source. Dashed line: explosion, about the start of 2022."
coords:
  ra_deg: 81.786458
  dec_deg: -46.0694
  epoch_mjd: null
identifiers: ["AT 2022jk", "Gaia22act", "T202509290527088m460410", "ESO 253-G005 (host)"]
summary_rows:
  - {label: "status", value: "candidate, awaiting an optical spectrum", dim: "the explosion itself was never classified"}
  - {label: "X-ray flux, 0.2-2.3 keV", value: "about 2.6e-14 erg/s/cm2", dim: "1.7-4.6e-14 with calibration; October-December 2024; about 1.2e40 erg/s at 62 Mpc"}
  - {label: "infrared, 4.6 µm", value: "+43 ± 4% by February 2024", dim: "NEOWISE, galaxy plus supernova; steady 2014-2021"}
  - {label: "visible light, 2025", value: "r = 20.66 ± 0.04, i = 21.91 ± 0.13", dim: "DECam, 29 September 2025, after subtracting a 2018 image; about 3.7 years after the explosion"}
reproduce:
  command: "python3 findings/code/at2022jk-supernova-late-xray-infrared/analyze.py figure.png"
  files:
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/analyze.py, label: "All numbers and the figure, no network"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/results.txt, label: "Output of analyze.py"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/einstein_probe.csv, label: "Einstein Probe FXT counts per visit"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/xray_events.csv, label: "X-ray photon positions, aligned to eROSITA sources"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/erass3_within_15arcmin.csv, label: "eRASS:3 catalogue entries nearby"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/gaia_alert.csv, label: "Gaia alert light curve"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/neowise.csv, label: "NEOWISE single exposures"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/decam.csv, label: "DECam difference photometry"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/decam_r_stamps.csv, label: "DECam r images: 2018, 2025 and difference"}
    - {path: findings/code/at2022jk-supernova-late-xray-infrared/spherex_apertures.csv, label: "SPHEREx fluxes and positions, 2025-2026"}
  data_inputs: "ESA EPSA Einstein Probe FXT (12 visits listed in einstein_probe.csv); Gaia Photometric Science Alerts; IRSA NEOWISE-R and SPHEREx; NOIRLab DECam (2018-02-22, 2025-09-29, 2025-10-09); eRASS:3; DES DR2; CASDA (RACS, VAST); TNS; NED"
credit:
  observed_by: "Gaia Alerts and GW-MMADS (optical transient); Einstein Probe FXT; NEOWISE; DECam; SPHEREx; eROSITA"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks): X-ray source, infrared rise and their link to the explosion. Explosion: Gaia Alerts. 2025 detection: GW-MMADS"
data:
  survey: "Einstein Probe FXT, NEOWISE, DECam, Gaia Alerts, SPHEREx, eRASS:3"
  release: "Public data on 2026-12-28"
  usage_rules: "Public archives"
known_check:
  date: "2026-12-28"
  sources: [TNS, GCN, arXiv, OpenAlex, "HEASARC X-ray catalogues", "eRASS:3", Skydex]
  result: "The optical transient is known: reported to TNS by Gaia Alerts (2022-01-10) and detected again by GW-MMADS on 2025-09-29 (r = 20.63), with no class or spectrum. No report of its X-rays or infrared rise was found. Not checked: ATel, TNS AstroNotes, ADS full text, SIMBAD and VizieR at CDS (service down), and unpublished work."
reported_to: "not yet"
---

## Plain-language summary
A star that exploded in a nearby galaxy around the start of 2022 should have faded from view, but it still shines in X-rays, infrared and red light years later, probably because the blast is hitting gas the star shed before it died. **This is a candidate: we are waiting for a spectrum to confirm it, and none is scheduled yet.**

## Introduction
Gaia reported AT 2022jk in January 2022 and nobody classified it. We matched every X-ray detection in 762 public Einstein Probe observations to Gaia's transient alerts; this one had no X-ray catalogue entry.

## Methods
We stacked 12 Einstein Probe visits and aligned them to eROSITA sources. We measured the galaxy's infrared light and position in NEOWISE, and subtracted a 2018 DECam image from images taken on two nights in 2025. The X-ray flux scale is empirical, not a spectral fit.

## Results

| Quantity | Value |
|---|---|
| Brightest seen by Gaia | G = 17.69, absolute magnitude about -16.3 |
| Soft X-rays (0.5-2 keV) | 53 counts, 12.4 expected from background |
| Hard X-rays (2-7 keV) | 22 counts, 3.3 expected from background |
| 4.6 µm light, February 2024 | 1.43 ± 0.03 × level before 2022 |
| Extra infrared, colour temperature | about 570 K (two bands) |
| 2025 colour, r - i | -1.23 ± 0.11 |

**All three signals point to the explosion, not the galaxy's centre.** As the infrared rose, the galaxy's measured position moved 2.6 arcsec toward it. The 2025 light lies within 0.2 arcsec of it. The X-ray position fits it better than the nucleus for every image width tried (2ΔlnL 9 to 21), with a known neighbour 41 arcsec away included in the fit.

## Discussion
Late X-rays, warm dust and strong red light, possibly H-alpha, are what a supernova striking dense gas would show. The images only suggest H-alpha; a spectrum must show it. The infrared and visible light both sit at the explosion, so the case does not rest on X-rays alone. An unrelated X-ray binary at that spot is not excluded.

The pre-explosion X-ray limit is approximate: most eRASS:3 entries nearby are brighter than about 9e-15 erg/s/cm2. SPHEREx positions in 2025-2026 still lean toward the supernova at 4-5 µm, but no SPHEREx image predates the explosion. ASKAP catalogues list no radio source there.

An optical spectrum is the decisive test. This entry will be updated with the result, whichever way it goes.
