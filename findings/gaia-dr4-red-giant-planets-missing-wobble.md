---
id: gaia-dr4-red-giant-planets-missing-wobble
name: "Reported planets of 18 large red giants"
batch_count: 18
short_description: "As a group, planets reported around large red giants do not show the wobble in Gaia that they should cause"
claim: "Gaia DR4 epoch astrometry of 18 giant stars with R >= 21 Rsun and a published radial-velocity planet does not show, as a group, the reflex motion that the published orbits require: the fraction of the 18 signals that are orbital is 0.17 (below 0.43 at 95%). Without five planets already doubted from velocities the limit weakens to 0.70, which is only suggestive. This is a group statement; no single planet is refuted."
claim_type: reanalysis
kind: exoplanet population test
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry
uat:
  - Astrometric exoplanet detection
  - Radial velocity
  - Red giant stars
  - Exoplanets

discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-23"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: "findings/assets/gaia-dr4-red-giant-planets-missing-wobble/group_result.webp"
  figure_caption: "Left: summed evidence for 18 large giants. Right: planets of similar expected power (4-60) by stellar radius."

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

# sample list in alphabetical order, not a ranking
identifiers:
  - "11 UMi b"
  - "17 Sco b"
  - "BD+37 3172 b"
  - "HD 112300 b"
  - "HD 113996 b"
  - "HD 158996 b"
  - "HD 18438 b"
  - "HD 19615 b"
  - "HD 208527 b"
  - "HD 220074 b"
  - "HD 24064 b"
  - "HD 36384 b"
  - "HD 47536 b"
  - "HD 4760 b"
  - "HD 66141 b"
  - "bet Cnc b"
  - "eps CrB b"
  - "tau Gem b"

summary_rows:
  - label: sample
    value: "18 published planets of giants with R >= 21 Rsun"
    dim: "50 d < P < 2200 d, required wobble > 0.02 mas; latest orbit fitted to the most velocities"
  - label: orbital fraction
    value: "0.17 (68% 0.06-0.32), below 0.43 at 95%"
    dim: "0.34 (below 0.70) without five planets already doubted from velocities: suggestive only"
  - label: like-for-like dwarfs
    value: "0.76 (0.68-0.84) for 73 of similar power, but 0.50 (0.29-0.71) for the 8 that are also bright"
  - label: wobble found / required
    value: "0.21 (below 0.43 at 95%) for large giants"
    dim: "0.95 (95% 0.86-1.04) for 40 dwarfs with G < 6.8, but 0.53 (0.10-0.81) for the 8 of similar power"
  - label: chance
    value: "about 5% to match real bright dwarfs of similar power"
    dim: "0.7% if the small number of such dwarfs is ignored"

viewer_data:
  export_pill: "Gaia DR4 wobble test · published planets of large giants"
  plot:
    mode: scatter
    title: "Planets of similar expected power (4-60): chance that a real planet looks this absent"
    x_label: "Stellar radius (Rsun)"
    y_label: "Probability (group test input, not a verdict)"
    x_log: true
    y_log: true
    y_ref: 0.05
    legend_pos: bottom-left
    series:
    - label: "Dwarfs and subgiants (73)"
      color: '#2a78d6'
      style: points
      points:
      - [1.42, 0.5667]
      - [3.18, 0.2000]
      - [0.98, 0.0017]
      - [2.01, 0.0067]
      - [1.27, 0.7967]
      - [1.90, 0.2567]
      - [0.97, 0.9967]
      - [1.18, 0.0533]
      - [1.48, 0.1600]
      - [1.21, 0.3200]
      - [1.23, 0.0867]
      - [1.26, 0.8833]
      - [1.05, 0.4867]
      - [0.83, 0.6100]
      - [2.58, 0.0433]
      - [0.85, 0.0333]
      - [2.47, 0.2567]
      - [1.11, 0.8000]
      - [1.00, 0.1067]
      - [0.96, 0.0167]
      - [1.21, 0.8667]
      - [1.49, 0.0833]
      - [0.90, 0.1867]
      - [1.30, 0.3400]
      - [0.91, 0.4333]
      - [0.97, 0.0900]
      - [0.86, 0.7667]
      - [0.81, 0.4533]
      - [0.75, 0.2500]
      - [1.02, 0.4533]
      - [1.07, 0.1733]
      - [0.51, 0.1467]
      - [1.02, 0.2600]
      - [2.57, 0.3933]
      - [1.80, 0.4867]
      - [1.33, 0.1433]
      - [1.47, 0.7133]
      - [1.47, 0.1367]
      - [0.95, 0.6333]
      - [1.38, 0.6200]
      - [2.30, 0.4033]
      - [0.83, 0.6733]
      - [1.04, 0.8767]
      - [4.63, 0.1533]
      - [1.08, 0.0067]
      - [1.19, 0.6933]
      - [0.85, 0.7800]
      - [1.08, 0.8800]
      - [0.68, 0.4533]
      - [1.90, 0.6333]
      - [1.55, 0.9000]
      - [1.55, 0.4767]
      - [1.05, 0.6100]
      - [0.42, 0.4000]
      - [1.93, 0.3067]
      - [1.13, 0.5000]
      - [0.78, 0.8867]
      - [1.67, 0.6267]
      - [1.04, 0.7833]
      - [1.13, 0.9200]
      - [0.68, 0.0400]
      - [0.83, 0.9333]
      - [0.62, 0.6100]
      - [0.73, 0.2167]
      - [1.53, 0.0267]
      - [0.87, 0.3933]
      - [0.83, 0.4633]
      - [1.04, 0.0800]
      - [1.24, 0.9967]
      - [0.88, 0.8800]
      - [1.42, 0.6200]
      - [1.32, 0.5467]
      - [1.38, 0.4767]
    - label: "Smaller giants (42)"
      color: '#e8a33d'
      style: points
      points:
      - [1.97, 0.2167]
      - [5.08, 0.5767]
      - [13.84, 0.1567]
      - [12.35, 0.3633]
      - [4.41, 0.2667]
      - [5.43, 0.1133]
      - [11.12, 0.0100]
      - [4.68, 0.1067]
      - [8.56, 0.0033]
      - [18.80, 0.1667]
      - [9.00, 0.7300]
      - [10.28, 0.2400]
      - [4.96, 0.1867]
      - [5.39, 0.0200]
      - [10.71, 0.7067]
      - [13.76, 0.1800]
      - [12.38, 0.0633]
      - [13.20, 0.6900]
      - [4.94, 0.0067]
      - [12.24, 0.2567]
      - [4.50, 0.0033]
      - [5.03, 0.6167]
      - [4.20, 0.0567]
      - [18.11, 0.3467]
      - [8.03, 0.0017]
      - [5.44, 0.0967]
      - [10.31, 0.1733]
      - [4.83, 0.0600]
      - [8.80, 0.6267]
      - [4.10, 0.0367]
      - [5.13, 0.6667]
      - [4.54, 0.3433]
      - [11.21, 0.1900]
      - [4.63, 0.6900]
      - [5.77, 0.2233]
      - [4.21, 0.8100]
      - [20.58, 0.1233]
      - [4.74, 0.6533]
      - [5.27, 0.0300]
      - [4.53, 0.0067]
      - [10.09, 0.5700]
      - [20.90, 0.0300]
    - label: "Large giants (R >= 21 Rsun) (15)"
      color: '#d1495b'
      style: points
      points:
      - [25.11, 0.0300]
      - [21.40, 0.3433]
      - [88.47, 0.0033]
      - [51.10, 0.0033]
      - [26.80, 0.5100]
      - [65.80, 0.1000]
      - [50.24, 0.7867]
      - [32.30, 0.6200]
      - [42.40, 0.0033]
      - [21.00, 0.0233]
      - [50.30, 0.0017]
      - [38.40, 0.1233]
      - [29.79, 0.2600]
      - [23.47, 0.4500]
      - [54.92, 0.0033]

reproduce:
  command: "python3 findings/code/gaia-dr4-red-giant-planets-missing-wobble/reproduce.py --refit"
  files:
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/reproduce.py
      label: "Recomputes every number of this entry offline; --refit refits the large giants from the attached transits"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/exist.py
      label: "Orbit model and Bayes factor"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/planets.csv
      label: "308 published planets: orbit used, required wobble, group-test inputs (not verdicts on single planets)"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/injections.csv
      label: "606 pairs: published orbits in matched quiet giants, with and without an injected wobble"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/scale_likelihoods.csv
      label: "Likelihood of the ratio of found to required wobble per star"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/esa_rv_constrained.csv
      label: "Orbit sizes from ESA's own velocity-constrained fits, with the edge-on minimum"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/transits_large_giants.csv
      label: "Gaia DR4 epoch astrometry of the large giants, averaged per transit"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/tilt.py
      label: "Exclusion as a function of inclination"
    - path: findings/code/gaia-dr4-red-giant-planets-missing-wobble/ctrl_multi.py
      label: "Injection of published orbits in control giants"
  data_inputs: "Gaia DR4 EPOCH_ASTROMETRY via ESA DataLink; gaiadr4.gaia_source and rv_constrained_single_systems, rv_constrained_multiple_systems; NASA Exoplanet Archive ps and pscomppars (2026-12-23); orbits of four large giants from Soto+2015, Dollinger+2009, Lee+2013, Lee+2015."

credit:
  observed_by: "ESA Gaia (DR4); published radial-velocity surveys archived in the NASA Exoplanet Archive"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "Gaia DR4 + NASA Exoplanet Archive"
  release: "Gaia DR4 (December 2026)"
  usage_rules: "Public ESA Gaia archive and NASA Exoplanet Archive data"

known_check:
  date: "2026-12-24"
  sources:
    - "Teklu, Han & Tal-Or 2026 (zenodo 20555743): new velocities of 17 giants, eight planets called likely refutations"
    - "arXiv:2612.15775 (ESA Gaia DR4 exoplanet candidates): notes a too small wobble for the giant HIP 65891"
    - "arXiv:2612.07955 and 2612.15654 (Gaia DR4 against stellar companions as cause of long secondary periods)"
    - "gaiadr4.rv_constrained_single_systems: ESA fits of 17 of the 18 planets"
    - "arXiv astro-ph.EP, SR and IM listings of December 2026; web search; Skydex main, 2,234 entries"
  result: "Doubts about single planets of giants are not new. No earlier astrometric test of these published planets as a group was found. SIMBAD was offline."

reported_to: "not yet"
---

## Plain-language summary

A planet makes its star wobble, and its published velocity signal sets the smallest wobble allowed. For planets reported around large red giants, as a group, Gaia does not show the motion that the published orbits must cause.

## Introduction

The slow variations of large red giants can look like planets in velocity data. New velocities already led Teklu, Han & Tal-Or (2026, [zenodo 20555743](https://zenodo.org/records/20555743)) to doubt eight such planets, and ESA's planet paper ([arXiv:2612.15775](https://arxiv.org/abs/2612.15775)) found too small a wobble for one giant. New here is the test of the group.

## Methods

I took the 18 single planets in the NASA archive around giants with R ≥ 21 Rsun (above which Döllinger & Hartmann 2021 suspected false planets), periods of 50 to 2200 days and a required wobble above 0.02 mas. Two more hosts (β And, β UMi) have too few usable Gaia data. Each planet has its latest orbit fitted to the most velocities. For HD 47536 b the velocity amplitude was derived from the published minimum mass. Inclination, node and phase are free. The same orbits, injected in similar quiet giants, show what real planets would look like.

## Results

| Group | Planets | Orbital fraction (68%) |
|---|---|---|
| Large giants | 18 | 0.17 (0.06–0.32), below 0.43 at 95% |
| Large giants, similar power | 15 | 0.20 (0.08–0.36) |
| Without five doubted by Teklu et al. | 13 | 0.34 (0.16–0.56), below 0.70: suggestive only |
| Smaller giants, similar power | 42 | 0.31 (0.21–0.43) |
| Dwarfs and subgiants, similar power | 73 | 0.76 (0.68–0.84) |
| The same, only G < 6.8 | 8 | 0.50 (0.29–0.71) |

The summed evidence is ln BF = −18.5. Injections give +71 if all 18 were real (lowest 0.1%: +17) and −20 if none were. Real bright dwarfs of similar power look this absent in about 5% of draws (0.7% if their small number is ignored).

ESA's own velocity-constrained fits cover 17 of the 18. Leaving out HD 47536 b, which ESA fitted with an outdated orbit, six of 16 give an orbit smaller than the edge-on minimum by more than 2σ, against 6 of 65 dwarfs of similar power.

## Discussion

This is a statement about the group, and no single planet is refuted. The main weakness is the bright comparison: 40 dwarfs with G < 6.8 show 0.95 (0.86–1.04) of the required wobble, but the eight with the giants' power show only about half (0.53, 0.10–0.81). Smaller giants also score low and were not tested with injections.

Two planets (HD 24064 b, HD 158996 b) were noticed before the rules were frozen; without them the fraction is 0.21, below 0.50. No planet met the frozen rule for a single star. After a first look I changed the measure of similar power, because the first favoured the dwarfs, and after an independent check I updated outdated orbits. Gaia DR5 can decide the single cases.
