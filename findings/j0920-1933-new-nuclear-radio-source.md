---
id: j0920-1933-new-nuclear-radio-source
name: "A radio source at the nucleus of a nearby active galaxy that was not seen in 1998"
short_description: "The nucleus of a nearby active galaxy, not seen in radio in 1998, was a clear radio source by 2019"
claim: "Candidate new radio source at the nucleus of the type 2 active galaxy WISEA J092045.60+193327.6 (z = 0.030). FIRST did not detect it in October 1998 (below about 1.2 mJy at 1.4 GHz, a cautious limit), but RACS-mid measures 3.64 ± 0.17 mJy at 1.37 GHz in 2021. VLASS places it within 0.2 arcsec of the nucleus, and its 3 GHz flux fell by roughly 35-45% from 2019 to 2024 (2.4 to 3.2 sd). Ordinary variability of the active nucleus and a tidal disruption are both possible causes."
claim_type: new discovery
status: candidate
kind: radio-transient
uat: ["Radio transient sources", "Seyfert galaxies", "Active galactic nuclei", "Tidal disruption"]
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-24"
viewer: data-plot

coords:
  ra_deg: 140.190023
  dec_deg: 19.557650
  epoch_mjd: 58595

identifiers:
  - "WISEA J092045.60+193327.6"
  - "2MASS J09204561+1933275"
  - "Gaia DR3 635777209894228864"
  - "CRTS OBC_329"
  - "VLASS1QLCIR J092045.60+193327.8"

images:
  cutouts:
    - src: findings/assets/j0920-1933-new-nuclear-radio-source/first.webp
      label: "FIRST, 1.4 GHz, 1998: nothing at the nucleus. 1 arcmin across, north up, east left."
    - src: findings/assets/j0920-1933-new-nuclear-radio-source/vlass1.webp
      label: "VLASS, 3 GHz, April 2019: a point source at the nucleus. Same area."
  figure: findings/assets/j0920-1933-new-nuclear-radio-source/lightcurves.webp
  figure_caption: "Left: Catalina optical light curve. Right: radio flux, with the 2011 outburst marked."

summary_rows:
  - label: 1.4 GHz
    value: "below about 1.2 mJy (1998) → 3.64 ± 0.17 mJy (2021)"
    dim: "formal FIRST limit 0.62 mJy (3 sd); NVSS, with a wider beam, gives 0.5-1.2 mJy in 1993-1996, about 5 sd below RACS-mid"
  - label: 3 GHz
    value: "2.31 ± 0.14 → 1.96 ± 0.12 → 1.26 ± 0.14 mJy"
    dim: "April 2019, November 2021, April 2024; fitted with the telescope beam; the scale is uncertain by a further 10-15%"
  - label: position
    value: "0.13 arcsec (80 pc) from the Gaia nucleus"
    dim: "consistent with zero given VLASS Quick Look position errors"
  - label: 144 MHz
    value: "0.41 ± 0.07 mJy peak, 1.06 ± 0.25 mJy total (2022)"
    dim: "against 4.4 mJy at 0.9 GHz in the same year"
  - label: 2011 outburst
    value: "first seen at M = -18.6; faded with a 57-day e-folding time"
    dim: "CRTS OBC_329; Drake et al. list a fainter peak, M = -17.3; no link to the radio source is shown"
viewer_data:
  export_pill: "Radio source at an active nucleus · z = 0.030"
  plot:
    mode: time
    x_label: "Year"
    y_label: "Flux density (mJy)"
    legend_pos: top-left
    series:
    - label: "0.9 GHz (RACS-low)"
      color: "#15803d"
      style: points
      points:
      - [2019.30, 3.59, 0.31]
      - [2022.24, 4.41, 0.16]
      - [2024.00, 3.04, 0.17]
    - label: "1.4 GHz (NVSS, FIRST, RACS-mid)"
      color: "#111827"
      style: points
      points:
      - [1995.00, 0.50, 0.63]
      - [1998.79, -0.22, 0.12]
      - [2021.00, 3.64, 0.17]
    - label: "3 GHz (VLASS)"
      color: "#2563eb"
      style: points
      points:
      - [2019.31, 2.31, 0.14]
      - [2021.89, 1.96, 0.12]
      - [2024.33, 1.26, 0.14]

reproduce:
  command: python3 findings/code/j0920-1933-new-nuclear-radio-source/measure.py
  files:
    - path: findings/code/j0920-1933-new-nuclear-radio-source/measure.py
      label: "Recomputes the numbers here from the attached tables"
    - path: findings/code/j0920-1933-new-nuclear-radio-source/radio.csv
      label: "All radio measurements"
    - path: findings/code/j0920-1933-new-nuclear-radio-source/crts_nightly.csv
      label: "Catalina light curve, one row per night"
    - path: findings/code/j0920-1933-new-nuclear-radio-source/vlass_offsets.csv
      label: "VLASS offsets from the Gaia nucleus"
  repo: null
  data_inputs: "FIRST, NVSS, RACS, VLASS Quick Look and LoTSS DR3 images; Catalina, PTF, ZTF and WISE photometry; Gaia DR3 and DR4."

credit:
  observed_by: "VLA (FIRST, NVSS, VLASS); ASKAP (RACS); LOFAR (LoTSS); Catalina Surveys; SDSS"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "FIRST; NVSS; RACS; VLASS; LoTSS; Catalina"
  release: "RACS-low, mid and high; VLASS Quick Look epochs 1-3; LoTSS DR3; Catalina Surveys via its public light-curve service"
  usage_rules: "Public"

known_check:
  date: "2026-12-24"
  sources: ["SIMBAD (5 references by title)", "NED (19 references by title)", "TNS", "Drake+2019", "Zhang 2023", "Gaia DR4 variability", "Graham+2017", "Zhang+2022", "Somalwar+2023 (2 papers)", "Dykaar+2024", "Chen+2025", "Dai+2020", "MIRONG (Jiang+2021)", "Skydex"]
  result: "No report of the radio change found. Zhang (2023, ApJS 267, 36) already lists this galaxy among type 2 active nuclei with long-term Catalina variability; it has no radio data. The 2011 outburst is known (CRTS OBC_329, Drake+2019). The VLASS epoch 1 catalogue lists the source without comment. ATLAS and ASAS-SN light curves could not be obtained."

reported_to: "not yet"
---

## Plain-language summary
The centre of a galaxy about 420 million light-years away was not seen in radio in 1998 but was a clear radio source by 2019. It holds an active black hole that also varies in visible light, so this may be ordinary behaviour, or something rarer.

## Introduction
Active nuclei can brighten in radio when they eject new material. So can a black hole that has torn a star apart, sometimes years after the optical flare.

## Methods
We compared 1.4 GHz images from FIRST (October 1998) and RACS-mid (2021) at the positions of known active nuclei. This galaxy was one of 93 flagged objects. It failed both of that search's strict tests (2.96 and 2.52 against a required 3). We then set new rules for a follow-up, already knowing the main fluxes. VLASS fluxes come from fitting the telescope beam, because the brightest pixel reads low.

## Results
The formal FIRST limit is 0.62 mJy. One neighbour 6 arcmin away is also about half its RACS flux in FIRST. A similar loss here would put the 1998 limit near 1.2 mJy, still about 3 times below 2021. VLASS alone, scaled to 1.4 GHz, is 4.3 times the formal limit but only 2.3 times the cautious one. NVSS has a wider beam than RACS and lies about 5 sd below it, so FIRST did not simply miss extended emission.

The source is point-like and on the nucleus. Its 3 GHz flux fell by roughly 35-45% in five years (2.4 to 3.2 sd, including calibration). In 2022 it was far fainter at 144 MHz than at 0.9 GHz. That points to a compact source that absorbs its own low-frequency emission, and leaves little room for star formation.

Catalina data show one outburst, first seen on 2011 October 23 at M = −18.6. Drake et al. list a fainter peak, M = −17.3. It faded within months.

## Discussion
Zhang (2023, ApJS 267, 36) already lists this galaxy among type 2 active nuclei with long-term Catalina variability. Gaia DR4 flags the nucleus as variable and classifies it as an active nucleus (probability 0.999), so ordinary variability is a strong alternative.

A delayed radio flare after a tidal disruption in 2011 is possible, but the outburst may have been a supernova, or unrelated. We noticed it only after finding the radio change. We found no sufficiently deep radio image between 1998 and 2019, and no spectrum after 2005. New radio and optical spectra would help.
