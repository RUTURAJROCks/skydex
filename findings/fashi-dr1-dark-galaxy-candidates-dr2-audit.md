---
id: fashi-dr1-dark-galaxy-candidates-dr2-audit
name: "Most FASHI DR1 Dark-Galaxy Candidates Are Missing from FASHI DR2: an Audit of the Monaci et al. 2026 List"
short_description: "Only 10 of 68 FASHI dark-galaxy candidates reappear in DR2; other sources with no visible galaxy mostly do"
claim: "Of 68 FASHI DR1 dark-galaxy candidates of Monaci et al. 2026 (cz 200-3500 km/s, |b| >= 20 deg), 10 (15%) have a FASHI DR2 source within 3 arcmin and 150 km/s; 61 (53-64, depending on the matching) are expected from DR1 sources of similar SNR, W50, flux and velocity. The lack of a visible galaxy explains only part of this: other DR1 sources with no galaxy seen in a blind image check, matched in SNR and W50, reappear at 63% (95% interval 35-91%). This does not show that any single candidate is false."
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
  figure_caption: "Share of FASHI DR1 sources found again in DR2 (3′, 150 km/s), by optical class and by SNR. Bars: 95% intervals."

coords: null

identifiers:
  - "Monaci et al. 2026, arXiv:2604.14699 (audited list)"
  - "Nazarova et al. 2026, arXiv:2604.09082 (first to call 9 of the 70 wrong detections)"
  - "FASHI DR1 (Zhang et al. 2024) · FASHI DR2 (Zhang et al. 2026, arXiv:2606.31539) · ALFALFA a.100 (Haynes et al. 2018)"

summary_rows:
  - label: candidates found again
    value: "10 of 68 (15%)"
    dim: "95% interval 7–25% · strict match (1.5′, 50 km/s): 8 of 68"
  - label: expected, similar sources
    value: "61 of 68 (53–64)"
    dim: "matched in SNR, W50, flux, velocity · range: other matching choices · mostly sources with a galaxy"
  - label: expected, no galaxy seen
    value: "43 of 68 (63%, 95% interval 35–91%)"
    dim: "planned control, matched in SNR and W50 · 26 of 38 before matching"
  - label: same, cleaned afterwards
    value: "44 of 68 (22 of 32 before matching)"
    dim: "made after seeing the result · leaves out one misplaced galaxy and five sources Monaci et al. rejected, four of them in DR2"
  - label: larger dark control
    value: "53 of 74 found again (cleaned: 48 of 63)"
    dim: "isolated only: 14 of 24 (cleaned: 9 of 15)"
  - label: misplaced galaxies in DR1
    value: "0 of 68 candidates"
    dim: "galaxies listed 1–6′ off and about 2000 km/s too low · dark controls: 1 of 38 by the rule · whole DR1: 15 of the 1,551 sources missing from DR2"
  - label: called wrong before
    value: "7 of the 68"
    dim: "Nazarova et al. 2026 · none of the 7 is in DR2"

reproduce:
  command: "cd findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit && python3 dark_control.py dark_class_sources.csv dark.json && python3 make_figure.py dark_class_sources.csv snr_bins.csv fig.png"
  files:
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/dgc_audit_per_candidate.csv
      label: Result and survey noise for each of the 68 candidates
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/audit_reproduce.py
      label: DR1-DR2 matching and matched controls (needs the public catalogues)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/results.json
      label: Output of audit_reproduce.py
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/snr_bins.csv
      label: Rates by DR1 SNR
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/monaci_dgc_ids.csv
      label: The 70 candidate IDs from the arXiv source package
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/dark_control.py
      label: Dark-source control, planned and cleaned (offline)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/dark_class_sources.csv
      label: Blind image class, fault flag and DR2 match for 675 sources
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/dark_control.json
      label: Output of dark_control.py
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/fault_check.py
      label: Search for misplaced galaxies (needs the public catalogues)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/fault_check.json
      label: Output of fault_check.py
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/fault_twins.csv
      label: The misplaced DR1 sources and their true positions
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/alfalfa_dropped_sources.csv
      label: 26 DR1 sources missing from DR2 that ALFALFA should see, with explanations
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/nazarova_empty_fields.csv
      label: The 49 empty fields of Nazarova et al. 2026 and their DR2 match
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/noise_check.py
      label: Survey noise around the candidates (needs the public catalogues)
    - path: findings/code/fashi-dr1-dark-galaxy-candidates-dr2-audit/make_figure.py
      label: Figure
  data_inputs: "FASHI DR1 Table 2 and DR2 Table 2 (links on zcp521.github.io/fashi); ALFALFA a100.code12.table2.190808.csv (egg.astro.cornell.edu/alfalfa/data); candidate list from the arXiv:2604.14699 source files; SDSS DR17, DESI DR1, SGA-2020 and Legacy Surveys DR9/DR10"

credit:
  observed_by: "FAST (FASHI survey team); Arecibo (ALFALFA team)"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "FASHI (FAST All Sky HI survey); ALFALFA; DESI Legacy Imaging Surveys"
  release: "FASHI DR1 (41,741 sources), FASHI DR2 (156,411 sources), ALFALFA a.100"
  usage_rules: "public catalogues"

known_check:
  date: "2026-12-23"
  sources: ["Skydex (all entries of the hunt hi-dark-galaxies)", "arXiv:2604.14699", "arXiv:2604.09082", "arXiv:2606.31539", "arXiv:2609.39152", "arXiv:2609.29852", "arXiv:2612.06403", "arXiv listing search to December 2026"]
  result: "Partly known. Nazarova et al. 2026 already marked 9 of the 70 candidates as wrong detections (7 of them in this sample). The DR2 paper says about 1,500 DR1 sources were not recovered and are most likely spurious, without discussing the candidates. The clock fault at Dec -5 is described by Monaci et al.; no mention of the strip near Dec +34.9 was found in their paper, the DR1 and DR2 papers, Nazarova et al. 2026, the FASHI web page or Skydex. On Skydex, the follow-up kwon-recovery to fashi-alfalfa-position-dependence (Wentao Li) finds a similar gap for a different list: 56 of 142 ALFALFA dark candidates of Kwon et al. 2025 are in DR2, against 119 of 142 matched controls; wallaby-dr2-lsdr10-south-hi-udgs-and-dark-audit reports the same pattern in WALLABY, and hi-dark-apertif-fashi-wallaby-census reports two of these candidates as not seen by Westerbork. No audit of the full Monaci list was found. FASHI DR1 sources used in other Skydex entries and missing from DR2: J070804.80+320731.3 and J081001.00+625346.0 (fashi-wallaby-twelve…); J142003.09+523043.2, J095256.90-044647.7, J141455.13+415552.5, J001847.80-003030.6 and J085601.74+631318.9 (census)."

reported_to: "not yet"
---

## Plain-language summary
Clouds of hydrogen with no stars could be nearly pure dark matter. A 2026 paper listed 70 candidates from FASHI, a survey with China's FAST telescope. Most are missing from the survey's second catalogue. Having no visible galaxy explains part of the loss, but not all.

## Introduction
Monaci et al. 2026 chose their candidates from FASHI DR1, before DR2 existed. They removed 15 suspect sources and warned that others may remain. DR2 adds new observations. Its authors say about 1,500 DR1 sources were not recovered and are "most likely spurious", from position errors or interference. Nazarova et al. 2026 had already called nine of the 70 wrong detections. On Skydex, Wentao Li found a similar gap for a separate list, from ALFALFA (56 of 142 in DR2). I ask how the Monaci list fares.

## Methods
I matched 2,924 DR1 sources (cz 200–3500 km/s, |b| ≥ 20°), 68 of them candidates, to DR2 within 3′ and 150 km/s. DR2 was checked partly with optical images, which could remove real starless clouds. So I built a control of other DR1 sources with no galaxy. An AI model classed 675 image cutouts without knowing which were candidates or had returned. The reading rules were fixed first.

## Results
- Ten of 68 candidates return. Similar DR1 sources predict 61 (53–64 with other matching choices).
- Higher noise is unlikely to explain this. Around all 58 missing candidates, DR2 lists the same sources with less noise than DR1 (median ratio 0.71). About five candidates may be too weak for DR2 (predicted SNR below 6.5). None lies in the sky at 22–23h that DR2 did not observe. Interference at a candidate's own frequency was not tested.
- The planned control returns at 63% (95% interval 35–91%), which predicts 43. By the rules fixed in advance, both the missing galaxy and the list itself contribute.
- Cleaned after I saw the result, the control returns 22 of 32 instead of 26 of 38, and predicts 44.
- DR2 keeps starless gas: 19 of 23 clouds that Nazarova et al. place in galaxy groups are in it. None of their 11 wrong detections is.
- Some DR1 sources are real galaxies listed at a wrong place and velocity. Monaci et al. describe this clock fault at Dec −5°. The same pattern appears near Dec +34.9° (RA 22.4–23.2h): 13 sources (12 galaxies) lie 2–6′ west of a known galaxy and about 2000 km/s too low. No candidate shows it.

## Discussion
This does not prove any candidate false. ALFALFA cannot decide: the candidates are too faint for it (0 of 7 seen, 1.6 expected).

The dark control is small, brighter than the candidates (median SNR 23 against 12) and often close to a galaxy. A faint galaxy missed in the images would raise its return rate. Monaci et al. kept only sources with no possible galaxy, which may concentrate false detections without any mistake on their part.

Sixteen new dark sources from DR2 are left out, because none has an independent HI detection. The ten candidates that return are the best targets. A pointed HI observation, or the FASHI spectra of the 58 missing ones, would settle each case.
