---
id: at-2021jve-radio-infrared-flare
name: "AT 2021jve"
short_description: "A 2021 flash in a galaxy's centre was followed by a long infrared glow and a radio flare that has since faded."
claim: >-
  The unclassified 2021 nuclear optical transient AT 2021jve has a radio counterpart: 5.12 ± 0.57 mJy at 1.66 GHz in
  January to March 2022 and 1.53 ± 0.17 mJy at 3 GHz in June 2023 (map noise; add about 10% for the flux scale), undetected
  in 2018-2021 and in November 2025. No earlier report of the radio source was found. The galaxy's 1.18 mag rise at
  4.6 microns, already listed as a variable in the VarWISE catalogue, began within weeks of the optical discovery.
  The WISE Transients Project alerts could not be searched and probably contain the infrared rise too.
claim_type: link
status: candidate
kind: nuclear transient of unknown type
uat:
  - Radio transient sources
  - Galaxy nuclei
  - Infrared sources
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: "findings/assets/at-2021jve-radio-infrared-flare/vlass.webp"
  cutout_label: "VLASS 3 GHz, four epochs, 41 arcsec wide (N up, E left)"
  fov_arcsec: 41
  figure: "findings/assets/at-2021jve-radio-infrared-flare/figure.webp"
  figure_caption: "Optical (top), mid-infrared (middle) and radio (bottom) history of AT 2021jve. Open triangles are 3-sigma limits. Grey crosses are later alerts that look like image-subtraction effects."
coords:
  ra_deg: 315.4352479
  dec_deg: -20.0293101
  epoch_mjd: null
identifiers: ["AT 2021jve", "ATLAS21mwi", "ZTF21abbcsyb", "LEDA 847207", "WISEA J210144.45-200145.5", "VarWISE J210144.45-200145.4"]
summary_rows:
  - {label: "Radio, 1.66 GHz", value: "5.12 ± 0.57 mJy", dim: "RACS-high, January to March 2022"}
  - {label: "Radio, 3 GHz", value: "1.53 ± 0.17 mJy", dim: "VLASS, 2023-06-12, map noise only; under 0.65 mJy (3 sigma) on 2025-11-22"}
  - {label: "Infrared rise, 4.6 µm", value: "1.18 mag", dim: "NEOWISE, 2021 to 2023"}
reproduce:
  command: "python3 findings/code/at-2021jve-radio-infrared-flare/analyze.py figure.png"
  files:
    - {path: findings/code/at-2021jve-radio-infrared-flare/analyze.py, label: "All numbers and the figure, no network"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/radio.csv, label: "Radio measurements"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/neowise.csv, label: "NEOWISE single exposures"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/ztf_alerts.csv, label: "All 82 ZTF alert detections (ALeRCE), later ones marked"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/gaia_dr4_epochs.csv, label: "Gaia DR4 epoch photometry, 2014-2020"}
    - {path: findings/code/at-2021jve-radio-infrared-flare/results.txt, label: "Output of analyze.py"}
  data_inputs: "CASDA AS110 RACS catalogues; CDS RACS HiPS; CADC VLASS quick-look images; IRSA NEOWISE-R; ALeRCE ZTF alerts; Gaia DR4 epoch photometry; IRSA VarWISE; TNS"
credit:
  observed_by: "ATLAS and ZTF (optical transient); ASKAP RACS; NRAO VLASS; NEOWISE"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"
data:
  survey: "RACS, VLASS, NEOWISE, ZTF"
  release: "RACS-low DR1, RACS-mid, RACS-high, RACS-low2; VLASS 1.1, 2.1, 3.1, 4.1 quick-look"
  usage_rules: "Public archives"
known_check:
  date: "2026-12-25"
  sources: [TNS, SIMBAD, NED, OpenAlex, Skydex, "VarWISE (arXiv 2605.19059)", "arXiv 2401.01403", "arXiv 2407.12097", "arXiv 2510.01773", "arXiv 2601.22309"]
  result: "The optical transient is known (TNS, reported by ATLAS and ALeRCE) and has no class, redshift or spectrum there. The infrared variability is catalogued as VarWISE J210144.45-200145.4, with automatic type 'sn' and no confidence value; the VarWISE paper does not name AT 2021jve. No report of the radio source was found. Not searched: the WISE Transients Project alerts (arXiv 2611.38160; no public query service or files found), ADS and AstroNotes."
reported_to: "not yet"
---

## Plain-language summary
In 2021 the centre of a galaxy flared in visible light. Archive data now show that radio waves appeared by early 2022 and had faded by late 2025, while the galaxy glowed in infrared for years. A star torn apart by a black hole and a star exploding inside dense gas could both do this, and the present data do not decide between them.

## Introduction
ATLAS reported AT 2021jve on 2021-04-15 in the galaxy LEDA 847207. It was never classified. Radio and infrared data help to show what such flares are.

## Methods
We compared the four public RACS catalogues to find sources bright in one epoch and absent in the others. This one was then measured in four VLASS epochs, NEOWISE, ZTF alerts and Gaia DR4. Limits use the local image noise. The brightest of about 500 random boxes in the 2023 VLASS image reached 0.70 mJy.

## Results
| Date | Band | Flux density (mJy) |
|---|---|---|
| 2018-02-12 | 3 GHz | < 0.51 |
| 2020-03-27 | 0.89 GHz | < 0.51 |
| 2020-11-05 | 3 GHz | < 0.53 |
| 2021-01-16/23 | 1.37 GHz | < 0.42 |
| January to March 2022 | 1.66 GHz | 5.12 ± 0.57 |
| 2022-04-09 | 0.89 GHz | 1.97 ± 0.22 |
| 2023-06-12 | 3 GHz | 1.53 ± 0.17 |
| 2025-11-22 | 3 GHz | < 0.65 |

Limits are 3 sigma. VLASS errors are map noise; with a 10% flux-scale error added, the fade from 2023 to 2025 is 4.3 sigma (5.0 without). The 2023 radio source lies 0.2 arcsec from the galaxy's infrared centre.

The galaxy was steady in NEOWISE for 14 visits (scatter 0.03 mag at 4.6 µm), then brightened by 1.18 mag, and its W1-W2 colour rose from 0.02 to 0.72. The optical flare stayed on a plateau (g about 18.6, r about 18.5) from May to mid-July 2021, then dropped by about 1 mag in a few weeks.

## Discussion
A tidal disruption and a supernova in dense gas are equal options. The nuclear position, the radio brightness and the slow infrared glow suit the first; the optical plateau and drop are ordinary for the second. A black hole switching on is not excluded.

The only redshift, z = 0.0406, is photometric (2MPZ). If it holds, the radio luminosity was about 1.9e29 erg/s/Hz and the infrared excess about 5e42 erg/s; an assumed redshift error of 0.015 changes both by factors from 2.5 down to 1.9 up. The radio points differ in date and frequency, so they give no clean spectrum or decay rate.

ALeRCE lists 11 later detections (July 2025 to October 2026). Ten are negative in i and one is positive in g, while ZTF direct photometry in g is flat at its pre-flare level, so they look like image-subtraction effects. Gaia DR4 flags the source as variable, but its data end in January 2020, before the flare. Its yearly median RP magnitudes agree within 0.03 mag; BP is less steady (17.18 to 17.35, the extreme from very few transits). G scatters more, as expected for an extended galaxy.

The WISE Transients Project alerts were not searched. An optical spectrum of the nucleus would give the redshift and test for an active nucleus.
