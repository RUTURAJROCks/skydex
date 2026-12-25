---
id: askap-j1448-6856-earlier-optical-high-state
name: "ASKAP J1448−6856: a long-period radio transient already bright in December 2017"
short_description: "Gaia DR4 shows a radio-pulsing white dwarf binary already bright in Dec 2017, months before the published start"
claim: >-
  The long-period radio transient ASKAP J144834−685644 (a known cataclysmic variable, 93.85 min period) was already bright in visible light
  on 2017-12-19, at least 132 days (4.3 months) before the published start of its 2018 bright state (between 2018-04-30 and 2018-05-19). Gaia DR4 measured it at
  G = 19.2-19.6 on 2017-12-19, 2018-02-07 and 2018-04-04, about 2.5-3 mag above quiescence. Whether it stayed bright between visits is unknown. The published start date rests on a SkyMapper
  non-detection on 2018-04-30, but those were 5-10 s exposures. We measure 5σ limits of about 17.8 (g), 17.7 (r) and 18.1 (i), too shallow to see the star at that brightness.
  Gaia also shows a separate brightening on 2018-12-29 (G = 19.4-19.6), after DECam had found it faint (g = 22.1-22.3) on 2018-08-04 and 05.
claim_type: measurement
status: candidate
kind: cataclysmic-variable
uat: ["Cataclysmic variable stars", "Radio transient sources", "AM Herculis stars"]
moving: false
known_host: true
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-25"
viewer: data-plot

coords:
  ra_deg: 222.142230
  dec_deg: -68.945441
  epoch_mjd: 57936

identifiers:
  - "ASKAP J144834-685644"
  - "Gaia DR4 5799949541928971648"
  - "SMSS DR4 1470928982"
  - "NSC DR2 190136_13981"

images:
  cutouts:
    - src: findings/assets/askap-j1448-6856-earlier-optical-high-state/lightcurve.webp
      label: "Archival light curve. Arrows are SkyMapper g limits. The dotted line is the published earliest start of the bright state."

summary_rows:
  - label: before the published start
    value: "G = 19.56, 19.51, 19.21, 19.18"
    dim: "2017-12-19 (two scans), 2018-02-07, 2018-04-04; errors 0.02-0.03 mag"
  - label: SkyMapper 2018-04-30
    value: "limits g 17.8, r 17.7, i 18.1 (5σ)"
    dim: "5, 5 and 10 s exposures; a 19.2 mag star would give S/N below 2"
  - label: second brightening
    value: "G = 19.40, 19.58 on 2018-12-29"
    dim: "g = 22.06 and 22.33 on 2018-08-04 and 2018-08-05"
  - label: earlier quiescence
    value: "VR = 22.5-22.8"
    dim: "DECam, 2015-01-29 and 2016-05-28"
viewer_data:
  export_pill: "ASKAP J1448−6856 was bright 4.3 months before the published start"
  plot:
    mode: timeseries
    title: "Optical brightness of ASKAP J1448−6856"
    x_label: "MJD"
    y_label: "Magnitude"
    y_invert: true
    series:
      - label: "Gaia DR4, G"
        color: "#c1121f"
        style: points
        points:
          - [58106.00, 19.56, 0.02]
          - [58106.18, 19.51, 0.03]
          - [58156.89, 19.21, 0.02]
          - [58212.88, 19.18, 0.02]
          - [58264.19, 20.28, 0.02]
          - [58481.22, 19.40, 0.03]
          - [58481.29, 19.58, 0.03]
      - label: "DECam, g"
        color: "#2a9d8f"
        style: points
        points:
          - [58259.19, 20.03, 0.03]
          - [58334.05, 22.06, 0.09]
          - [58335.07, 22.33, 0.11]
          - [58602.26, 22.23, 0.09]
      - label: "DECam, VR"
        color: "#1d3f8f"
        style: points
        points:
          - [57051.28, 22.58, 0.10]
          - [57051.28, 22.77, 0.14]
          - [57536.16, 22.45, 0.12]
          - [57536.17, 22.58, 0.13]

reproduce:
  command: "python3 findings/code/askap-j1448-6856-earlier-optical-high-state/lightcurve.py"
  files:
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/lightcurve.py
      label: "Light curve and figure"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/depth.py
      label: "Measured depth of the SkyMapper images of 2018-04-30"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/data/EPOCH_PHOTOMETRY_J1448.csv
      label: "Input data"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/data/EPOCH_PHOTOMETRY_J1448nb.csv
      label: "Input data"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/data/nsc_dr2_meas.csv
      label: "Input data"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/data/smss_20180430_fluxes.csv
      label: "Input data"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/data/smss_depths.txt
      label: "Input data"
    - path: findings/code/askap-j1448-6856-earlier-optical-high-state/data/smss_field_stars.csv
      label: "Input data"
  repo: null
  data_inputs: "Gaia DR4 epoch photometry; NOIRLab Source Catalog DR2; SkyMapper DR4 images and catalogue"

credit:
  observed_by: "ESA Gaia; DECam (NOIRLab); SkyMapper"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "Gaia; DECam; SkyMapper"
  release: "Gaia DR4; NSC DR2; SkyMapper DR4"
  usage_rules: "Public"

known_check:
  date: "2026-12-25"
  sources: ["Skydex findings (24 Dec)", "arXiv", "OpenAlex", "SIMBAD mirror", "AAVSO VSX", "Anumarlapudi et al. 2025", "Mo et al. 2026", "Pelisoli & Hurley-Walker 2026", "web search"]
  result: "The object, its 2018 bright state and its nature are known. Anumarlapudi et al. date the start to 2018-04-30 to 2018-05-19 and found no Gaia source in DR3. They already say there may be several flaring episodes. Mo et al. give a bright state of at least two months. No use of the Gaia DR4 epochs was found. ADS was not searched."

reported_to: "not yet"
---

## Plain-language summary
ASKAP J1448−6856 is a pair of stars that sends out radio pulses. It was thought to have brightened in visible light in May 2018. New Gaia data show it was already bright in December 2017. The earlier images used to date the change were too shallow to show it.

## Introduction
Anumarlapudi et al. (2025, arXiv 2507.13453) found the object bright in 2018 and dated the start to between 30 April and 19 May, because SkyMapper did not see it on 30 April. Fitting the later fading gave an eruption on 6 May. They also said there may have been several flaring episodes. Gaia DR4 now gives brightness on individual dates.

## Methods
We combined Gaia DR4 epoch photometry with DECam and SkyMapper data, and measured the depth of the SkyMapper images of 30 April 2018 from their own field stars.

## Results
- **Bright before 30 April 2018.** Gaia recorded G = 19.56 and 19.51 on 2017-12-19, 19.21 on 2018-02-07 and 19.18 on 2018-04-04, with 8-9 CCD measurements per scan.
- **The non-detection was too shallow.** The 5-10 s SkyMapper exposures reach only about magnitude 18 (5σ).
- **It faded and came back.** It was at g = 20.0 on 21 May 2018, bright again (g = 19.1-19.3) on 18 July, and at g = 22.1-22.3 on 4-5 August. Gaia caught another brightening on 2018-12-29 (G = 19.4-19.6).
- **It is the same star.** The Gaia position is 0.13″ from the SkyMapper detection that the discovery paper identifies with the transient, within about 0.1″ of the DECam positions, and 1.0″ from the radio position.

## Discussion
The star was bright on several dates between December 2017 and July 2018. Whether it stayed bright in between is unknown; Gaia did not record it on 31 December 2017. An eruption on 6 May 2018 can no longer be the start. The repeated changes support the discovery paper's idea of several episodes, and resemble the high and low states of strongly magnetic systems (polars), an option raised by Mo et al. (2609.35980).

Limits of this result:
- **No start date.** Gaia scanned a star 3.5″ away 37 times up to 13 September 2017 without recording this one. That does not prove it was faint: on 25-26 May 2018, near G = 20.3, Gaia recorded it in only one of four scans.
- **One test failed narrowly.** Variable Gaia sources of similar brightness give a 0.17% chance of a match within 1″ of the radio position, above the 0.1% limit set beforehand. The identification rests on the closer optical match.
- **Filters differ.** G, g and VR are not the same, and Gaia used a default colour, so the 2.5-3 mag rise is approximate.
- **No radio data** exist for these dates, so any link between pulses and brightness is untested.
