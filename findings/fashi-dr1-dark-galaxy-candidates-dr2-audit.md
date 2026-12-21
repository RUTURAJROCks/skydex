---
id: fashi-dr1-dark-galaxy-candidates-dr2-audit
name: "Most FASHI DR1 Dark-Galaxy Candidates Are Not Found Again in FASHI DR2: an Audit of the Monaci et al. 2026 List"
short_description: "Only 10 of 68 FASHI DR1 dark-galaxy candidates reappear in FASHI DR2, vs about 61 expected from similar sources"
claim: "Of the 68 FASHI DR1 dark-galaxy candidates of Monaci et al. 2026 (arXiv:2604.14699) that lie in a like-for-like sample (cz 200-3500 km/s, |b| >= 20 deg), only 10 have a FASHI DR2 source within 3 arcmin and 150 km/s, against 61.1 expected from DR1 sources matched in SNR, W50, flux and velocity (89.9% reappear; P < 1e-10, a bound rather than an exact value because the controls overlap and candidates cluster on the sky); ALFALFA a.100 detects 0 of the 7 in its footprint (1.6 expected, P = 0.17). DR2's vetting used optical counterparts, so DR2 is not a neutral judge of optically dark sources, and this audit cannot say which candidates are spurious."
claim_type: audit
status: candidate
kind: hi-catalogue-audit
moving: false
hunt: hi-dark-galaxies
uat:
  - H I line emission
  - Dark matter
  - Low surface brightness galaxies
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-15"
viewer: figure

images:
  figure: findings/assets/fashi-dr1-dark-galaxy-candidates-dr2-audit/reappearance.webp
  figure_caption: "Fraction of FASHI DR1 sources found again in FASHI DR2 (within 3′ and 150 km/s), by DR1 signal-to-noise. Red: Monaci+26 dark-galaxy candidates. Blue: all other DR1 sources with the same velocity and latitude cuts. Error bars are 68% binomial intervals; labels give counts."

coords: null

identifiers:
  - "Monaci et al. 2026, arXiv:2604.14699 (FASHI DR1 dark-galaxy candidates, audited list)"
  - "FASHI DR1 (Zhang et al. 2024) · FASHI DR2 (Zhang et al. 2026, arXiv:2606.31539) · ALFALFA a.100 (Haynes et al. 2018)"

summary_rows:
  - label: found again in DR2
    value: "10 of 68 candidates (14.7%)"
    dim: "≤3′ and |Δv| ≤ 150 km/s · strict (≤1.5′, ≤50 km/s): 8 of 68"
  - label: expected from matched sources
    value: "61.1 of 68 (89.9%) · P < 1e-10"
    dim: "10 nearest DR1 non-candidates each in log SNR, log W50, log flux, cz (not matched in position) · 5 or 20 neighbours: 58.2 or 62.6 expected"
  - label: all other DR1 sources
    value: "98.0% found again (2,856 sources)"
    dim: "98.6% of all DR1 sources have some DR2 source within 10′, so DR2 covers the DR1 sky"
  - label: brightest candidates
    value: "7 of 24 with DR1 SNR > 15 found again"
    dim: "other DR1 sources at SNR 15–30: 886 of 903"
  - label: ALFALFA a.100 (other telescope)
    value: "0 of 7 candidates in its footprint detected"
    dim: "1.6 expected from matched sources · P = 0.17 (weak on its own)"
  - label: main caveat
    value: "DR2 vetting used optical counterparts"
    dim: "DR2 is not a neutral judge of optically dark sources"

reproduce:
  command: "python3 findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/audit_reproduce.py DR1.csv DR2.csv A100.csv findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/monaci_dgc_ids.csv out && python3 findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/make_figure.py out/snr_bins.csv out/results.json fig.png"
  files:
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/audit_reproduce.py
      label: Sky/velocity matching, matched controls, binomial tests (numpy, pandas, scipy)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/make_figure.py
      label: Figure
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/monaci_dgc_ids.csv
      label: The 70 Monaci+26 candidate FASHI DR1 IDs (from the paper's supplementary list)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/dgc_audit.csv
      label: Per-candidate result (68 rows)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/results.json
      label: All summary numbers
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/snr_bins.csv
      label: Rates by DR1 SNR (figure data)
  data_inputs: "FASHI DR1 Table 2 (zcp521.github.io/fashi); FASHI DR2 Table 2 (authors' CSTCloud share linked from zcp521.github.io/fashi); ALFALFA a.100 a100.code12.table2.190808.csv (egg.astro.cornell.edu/alfalfa/data); Monaci+26 candidate list from the arXiv:2604.14699 source files"

credit:
  observed_by: "FAST (FASHI survey team); Arecibo (ALFALFA team)"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "FASHI (FAST All Sky HI survey); ALFALFA"
  release: "FASHI DR1 (41,741 sources), FASHI DR2 (156,411 sources), ALFALFA a.100"
  usage_rules: "public catalogues"

known_check:
  date: "2026-12-21"
  sources: ["Skydex (hunt hi-dark-galaxies; findings fashi-wallaby-twelve… and hi-dark-apertif-fashi-wallaby-census use FASHI DR1 dark sources)", "arXiv:2604.14699", "arXiv:2606.31539", "arXiv:2609.39152", "arXiv:2604.09082"]
  result: "The DR2 paper says about 1,500 DR1 sources were not recovered and are most likely spurious, but does not discuss the dark-galaxy candidates; no per-candidate audit of the Monaci+26 list was found. Among FASHI DR1 sources used in existing Skydex findings, these are not found in DR2: J070804.80+320731.3 and J081001.00+625346.0 (fashi-wallaby-twelve…); J142003.09+523043.2, J095256.90-044647.7, J141455.13+415552.5, J001847.80-003030.6 and J085601.74+631318.9 (hi-dark-apertif-fashi-wallaby-census). 15 of the 22 DR1 sources in those findings do reappear."

reported_to: "not yet"
---

## Plain-language summary
Galaxies made almost entirely of hydrogen gas, with few or no stars, would be clean tracers of dark matter, and a 2026 paper listed 70 such "dark galaxy" candidates found by the Chinese FAST radio telescope's FASHI survey. When FASHI published its larger second catalogue, most of these candidates were not in it, while ordinary gas detections of the same strength almost all were.

## Introduction
Monaci et al. 2026 selected 70 optically dark HI sources within 50 Mpc from FASHI DR1. FASHI DR2 (Zhang et al. 2026) re-processed and extended the survey to 156,411 sources over about 19,500 deg², covering the DR1 sky. A real HI source should normally appear in both catalogues, so DR2 gives a cheap first test of the candidate list.

## Methods
I took the DR1 sources with cz 200–3500 km/s and |b| ≥ 20° (2,924 sources, including 68 of the 70 candidates; two lie at |b| < 20°) and looked for a DR2 source within 3′ and 150 km/s (strict version: 1.5′ and 50 km/s). For each candidate, the 10 most similar non-candidate DR1 sources in log SNR, log W50, log integrated flux and cz form a matched control set; the control reappearance rate gives the expected count and a binomial probability. As an independent-telescope check I matched ALFALFA a.100 code-1 sources (3′, |Δv| ≤ max(100, W50/2) km/s) for candidates inside the ALFALFA footprint (≥3 a.100 sources within 30′). The controls are matched in source properties, not in sky position. Two artefact checks: every candidate has DR2 sources within 30′ (DR2 covers it as well as it covers ordinary sources), and only 3 of the 58 vanished candidates have any DR2 source within 3′, at 10,000–22,000 km/s away, so a velocity-frame mismatch does not explain the losses. DR2 lists sources down to SNR 4, below DR1's minimum of 5, so its SNR cut cannot remove them; merging can explain at most about 3. All numbers were re-computed from the public catalogues with the attached script, which uses its own sky matching and reproduces the original pipeline's output exactly.

## Results
Only 10 of 68 candidates (14.7%) reappear in DR2, against 61.1 expected from matched controls (89.9%), P < 10⁻¹⁰ (the exact binomial value is not meaningful because the 680 control slots hold only 318 unique sources and the candidates cluster on the sky); with the strict match it is 8 versus 59.9. The result does not depend on the control choice (5 or 20 neighbours give 58.2 or 62.6 expected), and 98.0% of all other DR1 sources in the same cuts reappear. The gap holds at every signal-to-noise: among the 24 candidates with DR1 SNR > 15, only 7 reappear, while 886 of 903 other sources at SNR 15–30 do. ALFALFA detects none of the 7 candidates in its footprint, against 1.6 expected — consistent, but not significant on its own (P = 0.17).

## Discussion
The main caveat is that DR2 is not a neutral judge: its visual validation was supplemented by optical counterparts and it added optically guided extraction at known redshifts, so sources without an optical galaxy faced a harder bar in DR2. The matched controls are mostly optically identified galaxies and benefit from this. So this audit shows that the DR1 dark-galaxy list is strongly depleted in DR2. It does not show that any individual candidate is spurious. Still, DR2, which covers the DR1 sky, should normally re-find a genuine DR1 source at SNR above 15–20 (whether DR2 re-uses the DR1 scans is not stated in its abstract, so reappearing in DR2 is not independent confirmation either). 12 of the 17 vanished candidates with SNR > 15 have W50 ≥ 200 km/s (the median for all 68 is 93 km/s). Monaci+26 report broad linewidths as a property of these candidates, so this is not by itself a sign of RFI, and the narrow-line candidates are just as depleted: 7 of 52 reappear, against 89% for their controls. The 10 candidates that do reappear (listed in `dgc_audit.csv`) are the ones worth follow-up.

Left out: a separate search of FASHI DR2 for new optically dark sources in the same velocity range produced 16 isolated candidates. I do not list them here because none has an independent HI detection, and this audit shows that dark FASHI sources are where false detections concentrate. The decisive test for any candidate, old or new, is a pointed HI re-observation (FAST, GBT or interferometric) at the catalogued position and velocity.
