---
id: 6dfgs-wrong-quasar-redshifts
name: Eighteen quasars with a wrong redshift in the 6dF Galaxy Survey
batch_count: 18
short_description: "18 quasars, one a radio calibrator, are much farther away than their survey redshifts say"
claim: "Eighteen quasars whose redshifts are listed as reliable in 6dFGS DR3 (2009) have the wrong value because an emission line was misidentified, for example 1.84 instead of 0.57 for the G = 15.9 quasar WISEA J085642.90-150910.4. Gaia DR3 (2022) already gave automatic redshifts close to the new values; what is new is the check against the archived 6dF spectra."
claim_type: correction
kind: quasar
uat:
  - Quasars
  - Redshift surveys
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/6dfgs-wrong-quasar-redshifts/figure.webp
  figure_caption: "6dF spectra (left) and Gaia DR4 spectra (right). Dotted orange: published redshift. Solid teal: new."
coords:
  ra_deg: 134.178833
  dec_deg: -15.152833
  epoch_mjd: null
identifiers:
  - WISEA J085642.90-150910.4
  - Gaia DR4 5733690256790128768
  - PKS 0150-334
  - PKS 2256-388
summary_rows:
  - label: J0856-1509
    value: "z = 1.842 (published 0.570)"
    dim: "G = 15.9, C IV 38 sigma"
  - label: PKS 0150-334
    value: "z = 1.92 (published 0.612)"
    dim: "1.4 Jy at 5 GHz, C IV 10 sigma"
  - label: PKS 2256-388
    value: "z = 2.10 (published 0.711)"
    dim: "C IV"
  - label: Check objects
    value: "21 of 21 right"
    dim: "correct redshift known from SDSS, 2QZ, DESI or Hon et al."
reproduce:
  command: "python3 findings/code/6dfgs-wrong-quasar-redshifts/recompute.py"
  files:
    - path: findings/code/6dfgs-wrong-quasar-redshifts/recompute.py
      label: Recomputes all redshifts from the extracted spectra
    - path: findings/code/6dfgs-wrong-quasar-redshifts/objects.csv
      label: All 41 objects with old and new redshift and status
    - path: findings/code/6dfgs-wrong-quasar-redshifts/gaia_test.py
      label: Tests old against new redshift on the Gaia DR4 spectra
    - path: findings/code/6dfgs-wrong-quasar-redshifts/failed_spectra_39.csv
      label: Side list of 39 quasars from failed 6dF spectra
  repo: null
  data_inputs: "6dFGS DR3 (WFAU Edinburgh), Gaia DR4 (ESA archive)"
credit:
  observed_by: "6dF Galaxy Survey, UK Schmidt Telescope (2001-2006); ESA Gaia"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"
data:
  survey: 6dF Galaxy Survey
  release: DR3
  usage_rules: public
known_check:
  date: "2026-12-24"
  sources: [SIMBAD, NED, Milliquas v8, SDSS DR18 and DR20, DESI DR1 tiles, Hon et al. 2025, AT20G, BZCAT, OCARS, Quaia, CatSouth, AllBRICQS 2023, Skydex]
  result: "No corrected slit-spectrum redshift found for these 18. NED and a SIMBAD mirror still list the wrong value for nearly all (for PKS 0150-334, SIMBAD has 0.610 from another source). OCARS now also shows the Gaia DR3 value for two. DESI DR1 already has two others, which are counted as checks."
reported_to: "not yet"
---

## Plain-language summary
A quasar's distance comes from recognising a bright line in its spectrum. For eighteen quasars observed between 2001 and 2006 one line was mistaken for another, so catalogues place them too close; the brightest is about 18 times more luminous than its listed redshift implies.

## Introduction
The 6dF Galaxy Survey gives redshifts for about 110,000 southern sources. Hon et al. (2025) corrected 38 of its active galaxies. Gaia DR3 (2022) already gave automatic redshifts close to the new values for all 18, repeated in Quaia (17 of 18) and CatSouth. What is new is the check against the archived 6dF spectra.

## Methods
I compared reliable (quality 3 and 4) 6dFGS redshifts with Gaia DR4 in a 2,805 square degree sector (266 quasars) and in the catalogue of Hon et al. (1,776 quasars, added after seeing the first result). Where they differed by more than 2% in 1+z, the archived spectrum was refitted blindly, with thresholds fixed beforehand on known objects. Gaia's spectra were then fitted at the old and the new redshift.

## Results
Of 41 contradicted redshifts, 21 had already been corrected elsewhere, two of them in DESI DR1, and the refit is right for all 21. For two more, SIMBAD holds about the right value. The other 18 are 13 secure and 5 probable; `objects.csv` lists all 41.

| Test | Result |
| --- | --- |
| Agreeing quasars refitted (control) | 59 of 60 pass, all at the right redshift |
| Gaia spectrum prefers the new redshift | 41 of 41 |
| Same test where the published redshift is right (control) | 0 of 10 |
| Disagreements where Gaia DR4 was wrong | 51 |

In 11 of the 18, C IV or C III] was read as Mg II.

## Discussion
The 6dF spectrum alone does not decide for PKS 0150-334, PKS 2256-388, g0456397, g2149087, g0339202 and g2347011; there Gaia's spectrum decides, and for g2347011 the 6dF fit even prefers the old value. g0451251-131929 was first dropped as weak and restored as probable after its Gaia spectrum was seen; Gaia DR4 lists 1.04, Gaia DR3 2.11. 6dFGS itself has a second, low-quality spectrum of g1217288-270147 at 1.635. With 21 of 21 checks right, the error rate is below about 13% (95% confidence). One new spectrum reaching 9000 Angstrom would settle each case. Not checked: where the similar 0.610 for PKS 0150-334 in older catalogues came from.

Side list: 39 quasars whose failed 6dF spectra confirm the redshift Gaia already gave; 6dFGS had recorded about the right value, marked unreliable, for 20. For g1035446-192539 I find 0.109, but NED lists 0.077.
