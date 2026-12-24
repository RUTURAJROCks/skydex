---
id: gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries
name: "Three nearby red-dwarf eclipsing binaries that Gaia DR4 flags without an eclipse period"
batch_count: 3
short_description: "Three red-dwarf eclipsing binaries 58-87 pc away, with eclipse periods Gaia DR4 does not give"
claim: "Eclipse periods for three nearby M-dwarf eclipsing binaries that Gaia DR4 classifies as eclipsing but gives no eclipse period for. (1) Gaia DR4 867734477859253760 (TIC 130160111, 58 pc): P = 5.65553 ± 0.00001 d, two near-equal eclipses of 0.34 mag; alternate eclipses arrive 3.6 ± 0.2 min early and late, which a single 2.83 d orbit cannot do, and an archival LAMOST spectrum is fitted better by two stars about 48 km/s apart than by one. (2) Gaia DR4 824595139142216192 (TIC 105488692, 65 pc): P = 0.7530662 ± 0.0000002 d, with unequal primary and secondary eclipses; Gaia DR4 lists the same period as a rotation period. (3) Gaia DR4 1156578862533833088 (TIC 460395532, 87 pc): eclipses 0.12 mag deep every 1.750886 d, on a 3.50177 d orbit; Glusman et al. (2026) reported these eclipses first, under the neighbour TIC 460395530 and at 4.67 d. Periods come from ZTF, and TESS independently shows the eclipses of all three within about 4 minutes of the ZTF-only predictions."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat: ["Eclipsing binary stars", "M dwarf stars", "Detached binary stars"]
moving: false
known_host: true
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-22"
viewer: data-plot

coords:
  ra_deg: 117.252486
  dec_deg: 24.772396
  epoch_mjd: 58850.4

identifiers:
  - "Gaia DR4 867734477859253760"
  - "TIC 130160111"
  - "LAMOST J074900.62+244621.0"
  - "Gaia DR4 824595139142216192"
  - "TIC 105488692"
  - "2MASS J09381412+4659292"
  - "Gaia DR4 1156578862533833088"
  - "TIC 460395532"
  - "2MASS J15081994+0516494"

images:
  cutouts:
    - src: findings/assets/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/folds.webp
      label: "ZTF (left) and TESS (right) light curves of the three stars, folded at the periods given. Star 3 is drawn at twice its eclipse spacing."

summary_rows:
  - label: star 1 (lead)
    value: "867734477859253760 · G 13.8 · 58 pc · P = 5.65553 ± 0.00001 d"
    dim: "two eclipses per orbit, 0.336 ± 0.005 mag (ZTF r); alternate TESS depths 25.9% and 25.7%, times offset by 3.62 ± 0.19 min"
  - label: star 2
    value: "824595139142216192 · G 16.5 · 65 pc · P = 0.7530662 ± 0.0000002 d"
    dim: "primary 0.40 ± 0.02 mag (ZTF r); secondary at half phase, 14 sd in TESS"
  - label: star 3
    value: "1156578862533833088 · G 14.2 · 87 pc · P = 3.50177 d"
    dim: "0.12 ± 0.02 mag (ZTF r); one eclipse every 1.750886 d; wide companion 7.9 arcsec away"
  - label: TESS check
    value: "32, 29 and 6 eclipses timed one by one"
    dim: "star 1 at -0.3 and +3.3 min (alternating), star 2 at -0.7 ± 0.2, star 3 at -1.1 ± 0.3 min from the ZTF-only predictions"
  - label: known before
    value: "Gaia DR4 class ECL (0.94, 0.75, 0.80), no eclipse period"
    dim: "star 2: same period in Gaia DR4 as a rotation period; star 3: eclipses in Glusman et al. (2026), under its neighbour; star 1: nothing found"
viewer_data:
  export_pill: "Nearby M-dwarf eclipsing binary · P = 5.6555 d · 58 pc"
  plot:
    mode: time
    x_label: "Orbital phase of star 1 (P = 5.65553 d)"
    y_label: "Relative flux, ZTF r"
    y_ref: 1.0
    legend_pos: bottom-right
    series:
    - label: "ZTF r: single points near eclipse, averages elsewhere"
      color: "#dc2626"
      style: points
      points:
      - [-0.24568, 1.0018, 0.0046]
      - [-0.24181, 0.9982, 0.0029]
      - [-0.23543, 1.0016, 0.0043]
      - [-0.22940, 1.0063, 0.0037]
      - [-0.22443, 0.9920, 0.0053]
      - [-0.21295, 0.9911, 0.0038]
      - [-0.19923, 0.9989, 0.0015]
      - [-0.19284, 1.0004, 0.0018]
      - [-0.18721, 0.9988, 0.0016]
      - [-0.18146, 1.0046, 0.0023]
      - [-0.17462, 1.0029, 0.0015]
      - [-0.17040, 1.0039, 0.0014]
      - [-0.15474, 1.0025, 0.0022]
      - [-0.15343, 1.0058, 0.0038]
      - [-0.14311, 0.9923, 0.0084]
      - [-0.13944, 1.0097, 0.0030]
      - [-0.13291, 1.0080, 0.0015]
      - [-0.12853, 1.0043, 0.0030]
      - [-0.12058, 0.9984, 0.0031]
      - [-0.11357, 1.0010, 0.0045]
      - [-0.11051, 0.9911, 0.0036]
      - [-0.09637, 1.0111, 0.0075]
      - [-0.09233, 1.0100, 0.0030]
      - [-0.08423, 0.9827, 0.0042]
      - [-0.07966, 0.9981, 0.0039]
      - [-0.07311, 1.0030, 0.0038]
      - [-0.06586, 1.0043, 0.0037]
      - [-0.05959, 0.9948, 0.0040]
      - [-0.05648, 1.0022, 0.0033]
      - [-0.04882, 0.9968, 0.0032]
      - [-0.04338, 0.9955, 0.0073]
      - [-0.03174, 0.9929, 0.0083]
      - [-0.02327, 0.9975, 0.0071]
      - [-0.01853, 0.9931, 0.0059]
      - [-0.01387, 0.9982, 0.0050]
      - [-0.01194, 0.9953, 0.0138]
      - [-0.01152, 0.9890, 0.0134]
      - [-0.01111, 0.9802, 0.0136]
      - [-0.01103, 0.9717, 0.0135]
      - [-0.01069, 0.9827, 0.0133]
      - [-0.01027, 0.9973, 0.0138]
      - [-0.00990, 1.0162, 0.0138]
      - [-0.00986, 1.0092, 0.0137]
      - [-0.00884, 1.0106, 0.0137]
      - [-0.00876, 0.9918, 0.0132]
      - [-0.00868, 1.0062, 0.0134]
      - [-0.00855, 0.9956, 0.0138]
      - [-0.00814, 0.9890, 0.0134]
      - [-0.00610, 0.9601, 0.0133]
      - [-0.00563, 0.9613, 0.0133]
      - [-0.00557, 0.9635, 0.0131]
      - [-0.00541, 0.9409, 0.0128]
      - [-0.00413, 0.8818, 0.0119]
      - [-0.00379, 0.8580, 0.0119]
      - [-0.00366, 0.8499, 0.0115]
      - [-0.00310, 0.8333, 0.0113]
      - [-0.00226, 0.7828, 0.0106]
      - [-0.00149, 0.7392, 0.0102]
      - [-0.00026, 0.7301, 0.0099]
      - [0.00063, 0.7388, 0.0102]
      - [0.00274, 0.8405, 0.0116]
      - [0.00299, 0.8437, 0.0114]
      - [0.00358, 0.8790, 0.0119]
      - [0.00400, 0.9167, 0.0124]
      - [0.00441, 0.9147, 0.0124]
      - [0.00443, 0.9261, 0.0125]
      - [0.00447, 0.9173, 0.0124]
      - [0.00482, 0.9302, 0.0126]
      - [0.00486, 0.9330, 0.0126]
      - [0.00528, 0.9655, 0.0131]
      - [0.00536, 0.9486, 0.0129]
      - [0.00556, 0.9640, 0.0134]
      - [0.00559, 0.9572, 0.0133]
      - [0.00614, 1.0130, 0.0140]
      - [0.00866, 1.0024, 0.0139]
      - [0.00876, 1.0082, 0.0140]
      - [0.00899, 0.9904, 0.0134]
      - [0.00923, 0.9987, 0.0138]
      - [0.01322, 1.0069, 0.0050]
      - [0.02266, 1.0011, 0.0056]
      - [0.03080, 0.9883, 0.0012]
      - [0.03486, 0.9878, 0.0034]
      - [0.04058, 0.9925, 0.0052]
      - [0.04669, 0.9922, 0.0041]
      - [0.05288, 0.9967, 0.0024]
      - [0.05706, 1.0008, 0.0029]
      - [0.06457, 0.9993, 0.0024]
      - [0.07136, 1.0000, 0.0019]
      - [0.07495, 0.9961, 0.0024]
      - [0.08374, 1.0203, 0.0090]
      - [0.08934, 0.9955, 0.0059]
      - [0.09653, 0.9910, 0.0053]
      - [0.09994, 1.0010, 0.0112]
      - [0.10797, 1.0099, 0.0018]
      - [0.11313, 1.0007, 0.0026]
      - [0.11837, 0.9979, 0.0023]
      - [0.12549, 0.9987, 0.0035]
      - [0.13118, 1.0026, 0.0030]
      - [0.13711, 0.9955, 0.0033]
      - [0.15611, 1.0067, 0.0073]
      - [0.16102, 1.0047, 0.0017]
      - [0.16728, 1.0076, 0.0017]
      - [0.17299, 1.0021, 0.0024]
      - [0.17875, 1.0049, 0.0029]
      - [0.18412, 1.0109, 0.0038]
      - [0.19191, 1.0077, 0.0095]
      - [0.19591, 0.9967, 0.0033]
      - [0.20335, 1.0045, 0.0021]
      - [0.21104, 1.0086, 0.0053]
      - [0.21501, 1.0055, 0.0028]
      - [0.22079, 1.0002, 0.0012]
      - [0.22897, 0.9841, 0.0108]
      - [0.23196, 1.0024, 0.0033]
      - [0.23953, 1.0059, 0.0020]
      - [0.24470, 0.9997, 0.0003]
      - [0.25099, 0.9935, 0.0034]
      - [0.26132, 1.0000, 0.0092]
      - [0.27506, 1.0006, 0.0060]
      - [0.28039, 1.0030, 0.0029]
      - [0.28749, 0.9999, 0.0015]
      - [0.29362, 1.0005, 0.0015]
      - [0.29888, 1.0046, 0.0037]
      - [0.30585, 1.0058, 0.0011]
      - [0.30929, 1.0099, 0.0010]
      - [0.31602, 0.9944, 0.0046]
      - [0.32242, 0.9887, 0.0054]
      - [0.33552, 0.9955, 0.0024]
      - [0.34155, 1.0029, 0.0029]
      - [0.34650, 1.0012, 0.0038]
      - [0.35393, 0.9988, 0.0024]
      - [0.35892, 0.9981, 0.0016]
      - [0.36447, 1.0001, 0.0063]
      - [0.37817, 0.9923, 0.0022]
      - [0.38814, 0.9969, 0.0042]
      - [0.39339, 1.0111, 0.0033]
      - [0.40242, 0.9949, 0.0048]
      - [0.40666, 1.0032, 0.0035]
      - [0.41289, 0.9974, 0.0033]
      - [0.41810, 1.0045, 0.0043]
      - [0.42573, 1.0067, 0.0092]
      - [0.43182, 1.0150, 0.0084]
      - [0.44895, 1.0073, 0.0040]
      - [0.45396, 1.0051, 0.0047]
      - [0.46153, 1.0086, 0.0050]
      - [0.46574, 1.0087, 0.0075]
      - [0.47307, 0.9975, 0.0027]
      - [0.47830, 1.0000, 0.0036]
      - [0.48913, 1.0013, 0.0139]
      - [0.49010, 0.9933, 0.0135]
      - [0.49026, 1.0003, 0.0136]
      - [0.49109, 0.9914, 0.0135]
      - [0.49152, 0.9953, 0.0135]
      - [0.49194, 0.9946, 0.0135]
      - [0.49207, 0.9833, 0.0136]
      - [0.49237, 1.0091, 0.0137]
      - [0.49269, 1.0039, 0.0136]
      - [0.49280, 0.9950, 0.0135]
      - [0.49440, 0.9373, 0.0130]
      - [0.49442, 0.9590, 0.0133]
      - [0.50102, 0.7326, 0.0099]
      - [0.50120, 0.7452, 0.0101]
      - [0.50137, 0.7261, 0.0098]
      - [0.50154, 0.7417, 0.0100]
      - [0.50171, 0.7561, 0.0102]
      - [0.50175, 0.7452, 0.0101]
      - [0.50178, 0.7461, 0.0101]
      - [0.50314, 0.8065, 0.0109]
      - [0.50428, 0.8651, 0.0120]
      - [0.50431, 0.8631, 0.0119]
      - [0.50916, 0.9943, 0.0138]
      - [0.50924, 0.9875, 0.0134]
      - [0.50932, 0.9874, 0.0134]
      - [0.50938, 0.9800, 0.0136]
      - [0.50940, 0.9982, 0.0138]
      - [0.50956, 0.9802, 0.0136]
      - [0.50972, 1.0021, 0.0136]
      - [0.51069, 0.9891, 0.0134]
      - [0.51086, 1.0025, 0.0139]
      - [0.51092, 0.9816, 0.0133]
      - [0.51094, 0.9955, 0.0138]
      - [0.51119, 0.9835, 0.0136]
      - [0.51170, 0.9908, 0.0134]
      - [0.51188, 1.0172, 0.0141]
      - [0.51196, 0.9994, 0.0138]
      - [0.51541, 0.9988, 0.0015]
      - [0.52093, 0.9979, 0.0015]
      - [0.52679, 0.9948, 0.0016]
      - [0.53307, 0.9986, 0.0021]
      - [0.53861, 0.9974, 0.0021]
      - [0.55145, 0.9976, 0.0053]
      - [0.56248, 0.9897, 0.0023]
      - [0.56809, 0.9982, 0.0053]
      - [0.57429, 1.0123, 0.0057]
      - [0.58037, 0.9982, 0.0046]
      - [0.58645, 1.0033, 0.0024]
      - [0.59272, 0.9910, 0.0094]
      - [0.59833, 0.9938, 0.0055]
      - [0.60472, 0.9866, 0.0060]
      - [0.61065, 1.0074, 0.0066]
      - [0.62332, 0.9931, 0.0009]
      - [0.62907, 0.9920, 0.0011]
      - [0.63448, 0.9941, 0.0012]
      - [0.64148, 0.9976, 0.0040]
      - [0.64705, 0.9986, 0.0042]
      - [0.65229, 0.9999, 0.0031]
      - [0.65936, 0.9949, 0.0066]
      - [0.66480, 0.9930, 0.0034]
      - [0.67012, 0.9979, 0.0039]
      - [0.67865, 1.0021, 0.0069]
      - [0.68289, 1.0085, 0.0020]
      - [0.68959, 1.0050, 0.0014]
      - [0.69492, 1.0056, 0.0016]
      - [0.70136, 1.0049, 0.0012]
      - [0.70651, 1.0055, 0.0017]
      - [0.71263, 0.9951, 0.0022]
      - [0.71905, 1.0026, 0.0027]
      - [0.72655, 0.9921, 0.0007]
      - [0.73081, 1.0019, 0.0015]
      - [0.73697, 0.9854, 0.0224]

reproduce:
  command: python3 findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/measure.py
  files:
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/measure.py
      label: "Eclipse spacing, times, depths, alternate-eclipse comparison and mid-orbit limits, from the attached light curves"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/timing.py
      label: "Times of single TESS eclipses, the early/late test for star 1 with its shuffle control, and the joint period"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/context.py
      label: "Star 3's neighbour at the eclipse times, brightness against stars of the same colour, dark-companion size"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/ztf_neighbour_1156578862533832960.csv
      label: "ZTF light curve of star 3's neighbour"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/gaia_50pc_comparison.csv
      label: "Parallax, G and colour of the red stars within 50 pc used for comparison (Gaia Catalogue of Nearby Stars)"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/spectrum_two_stars.py
      label: "One- versus two-star fits of the LAMOST spectrum, with 27 comparison stars and injected equal pairs (downloads spectra)"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/lamost_controls.csv
      label: "The LAMOST comparison stars"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/known.py
      label: "Position queries of 20 VizieR tables, each with a known-row test"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/plot.py
      label: "The figure"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/ztf_867734477859253760.csv
      label: "ZTF g and r light curve of 867734477859253760"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/ztf_824595139142216192.csv
      label: "ZTF g and r light curve of 824595139142216192"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/ztf_1156578862533833088.csv
      label: "ZTF g and r light curve of 1156578862533833088"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/tess_867734477859253760.csv
      label: "TESS light curve of 867734477859253760"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/tess_824595139142216192.csv
      label: "TESS light curve of 824595139142216192"
    - path: findings/code/gaia-dr4-867734477859253760-nearby-m-dwarf-eclipsing-binaries/tess_1156578862533833088.csv
      label: "TESS light curve of 1156578862533833088"
  repo: null
  data_inputs: "ZTF light curves (IRSA), TESS full-frame cutouts (MAST TESScut), LAMOST DR10 medium-resolution spectra, Gaia DR3 and DR4, VizieR catalogues."

credit:
  observed_by: "Zwicky Transient Facility (ZTF); NASA TESS; ESA Gaia; LAMOST"
  measured_by: "ZTF PSF photometry; TESS full-frame images; Gaia DR3 and DR4; LAMOST DR10"
  found_by: "Ruturaj Bhosale"

data:
  survey: "ZTF; TESS; Gaia; LAMOST"
  release: "ZTF public data via IRSA; Gaia DR4; LAMOST DR10 v2.0"
  usage_rules: "Public"

known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "Gaia DR4 rotation periods", "Rejected planet candidates (Glusman+2026)", "AAVSO VSX", "ZTF periodic variables (Chen+2020)", "ATLAS variables (Heinze+2018)", "ASAS-SN variables", "TESS EBs (Prsa+2022)", "Gaia DR3 eclipsing binaries", "Catalina (Drake+2014)", "TESS Ten Thousand (Kostov+2025, 2 tables)", "TESS periodic variables (Gao+2025)", "TESS short-period variables (Olmschenk+2024)", "TEQUILA (Ogunwale+2025)", "Gaia DR2 large-amplitude variables (Mowlavi+2021)", "ZTF classifications (Arevalo+2026)", "Gaia WD-MS binaries (Rebassa-Mansergas+2025; Nayak 2026)", "Gaia DR3 known-variable crossmatch (Gavras+2023)", "WISE variables (Petrosky+2021)", "Gaia EDR3 white dwarfs (Gentile Fusillo+2021)", "M&M TESS EBs (Oddo+2025, full table)", "TESS EB classification (Liu+2026, 20,196 systems, full table)", "TESS Objects of Interest", "Skydex findings"]
  result: "Star 1: no period or eclipsing classification found beyond the Gaia DR4 class. Star 2: Gaia DR4 lists 0.7529 ± 0.0003 d as a rotation period, which is the eclipse period. It also lists a weak astrometric orbit for star 2 (2.9925 d, significance 1.5), which is not a multiple of the eclipse period and is probably noise. Star 3: Glusman+2026 list its eclipses at 4.67 d under its neighbour TIC 460395530. The first version missed both. Star 1 has LAMOST velocities in Zhang+2022, which does not call it eclipsing. Each VizieR table returned a known row by position. SIMBAD lists stars 1 and 2, neither as eclipsing, and not star 3."

reported_to: "not yet"
---

## Evidence
- **How they were chosen.** Gaia DR4 classes these stars as eclipsing (ECL) but publishes no period. Of 124 such stars, 55 had enough ZTF data, and 17 of those gave a clear periodic signal. After checking catalogues, 3 had no published period and showed clear eclipses. The others were known, false, or uncertain (see Left out).
- **Star 1 is a pair of similar stars on a 5.65553 d orbit.**
  - Eclipses come about every 2.8278 d, but alternate ones run early and late. Timed one by one in TESS, the two sets differ by 3.62 ± 0.19 min (32 eclipses). Each of four sectors shows it (3.3 to 3.8 min), and none of 20,000 random relabellings exceeds 2.8 min. ZTF r alone gives 6.2 ± 1.6 min. A single 2.83 d orbit cannot do this; a very slightly eccentric 5.66 d orbit does (e cos ω about 0.0007).
  - The two eclipses have the same depth in TESS (difference 0.0015 ± 0.0018 of the flux), and nothing is seen midway between them (-0.0002, 0.2 sd).
  - A LAMOST medium-resolution spectrum from 2018-12-22 was taken at phase 0.58-0.59, when two 0.30-0.40 M☉ stars should differ by 50-59 km/s. It is fitted better by two stars than by one, at about 24 and 72 km/s. Three separate wavelength ranges give 24-28 and 72-80 km/s. The midpoint, about 48 ± 4 km/s, agrees with Gaia's average velocity (46.7 ± 2.4 km/s in DR3, 44.2 ± 2.1 in DR4).
- **Star 2 shows both eclipses.** The secondary falls midway between primaries and is the deepest dip at any other phase (14 sd in TESS). The star is 0.59 mag brighter than typical red dwarfs of its colour, as expected for a pair.
- **Star 3 eclipses in the brighter star of a wide pair.** Its neighbour, 7.9 arcsec away, has nearly the same parallax and motion. ZTF separates the two: at the eclipse times the star dims by 0.115 ± 0.010 mag and the neighbour by -0.004 ± 0.008 mag. The orbit is 3.50177 d, with two similar stars: Gaia's single-visit spectra settle this (see the follow-up on masses and sizes).
- **TESS confirms the timing.** The predictions used ZTF alone. TESS times were shifted by 69 s to match ZTF's time scale.

## Measured
| | Star 1 | Star 2 | Star 3 |
|---|---|---|---|
| Gaia DR4 | 867734477859253760 | 824595139142216192 | 1156578862533833088 |
| RA, Dec (2016.0) | 117.252486, +24.772396 | 144.558727, +46.991013 | 227.083237, +5.280419 |
| Mean eclipse spacing, ZTF only (d) | 2.827765 ± 0.000004 | 0.7530662 ± 0.0000002 | 1.750886 ± 0.000004 |
| Adopted orbit (d) | 5.65553 ± 0.00001 | 0.7530662 | 3.50177 |
| Eclipse time (HJD) | 2458850.8812 ± 0.0002 (earlier-running set) | 2459265.4787 ± 0.0002 | 2459699.7353 ± 0.0015 |
| Depth, ZTF r (mag) | 0.336 ± 0.005 | 0.40 ± 0.02 | 0.12 ± 0.02 |
| Half-width (min) | 50 ± 1 | 19 ± 1 | 43 ± 3 |
| Distance (pc) | 58.0 | 64.6 | 87.4 |
| Gaia G, BP-RP | 13.80, 2.43 | 16.51, 3.54 | 14.25, 2.60 |

Star 1's orbit and eclipse time come from ZTF r and TESS fitted together.

## Inferred
- **Star 1:** two similar early-to-mid M dwarfs. This is the one most worth following up: bright, detached, and with a longer orbit than 80% of the 1,292 systems in the largest TESS red-dwarf catalogue checked (Oddo+2025).
- **Star 2:** two mid M dwarfs of different surface brightness.
- **Star 3:** two similar M dwarfs that graze each other every 1.75 d. A faint companion on a 1.75 d orbit, left open in the first version, does not fit the spectra.

## Confidence
**Computed:** eclipse spacings, times, depths, star 1's 5.66 d orbit, the TESS comparisons and the two-star spectral fit. **Judgment:** the star types and reading star 1's LAMOST spectrum as two stars. Masses and sizes are in the follow-up.

## Left out
- **Evidence against an equal pair in star 1.** It is only 0.03 mag brighter than typical red dwarfs of its colour, while two equal normal stars should be about 0.75 mag brighter. The stars may be faint for their colour, for example metal-poor, but this is not shown. In the spectrum the second set of lines is also weaker than expected: strength ratio 0.37 overall (0.32-0.71 by range), against 0.74-1.0 for simulated equal pairs.
- **The spectrum does not prove two stars by itself.** A single star with lines broadened by about 45 km/s recovers about 75% of the improvement. Such a star would spin in under about 0.4 d, and TESS shows no such signal. Zhang+2022 gave this same spectrum low binary probabilities (medians 0.04-0.28). It is also noisy (signal-to-noise 11-14). Of 27 comparison red dwarfs, two gave a larger two-star signal and are probably binaries themselves; a third reached about half the target's. This test, and the early/late timing test, were made after the light-curve period was known.
- **How reliable the period search is.** On 12 eclipsing binaries with known periods it gave 4 correct, 1 at half the period, 1 wrong, 3 with no clear eclipse, and 3 without enough data. TESS is what confirms the periods here. No shuffled-time control was run for the search, and the losses from its cuts were not measured.
- **Star 3 rests on one TESS sector** with six eclipses. Alternate depths differ by 0.0023 ± 0.0029, which does not separate the two possible periods; the spectra do.
- TESS depths include light from other stars in the pixels and are not corrected. Some TESS points near sector edges are visibly disturbed (top right of the figure); they were kept.
- **A fourth star, not claimed:** Gaia DR4 1331586474764850560 is catalogued as a 0.0524 d pulsator but is a red dwarf. It may be a binary at twice that period; the evidence is weak.
- **Not checked:** where in the TESS pixels the dimming of stars 1 and 2 falls.

## Open questions
- One good spectrum near a quarter of an orbit after eclipse would test the masses in the follow-up.
- Why is star 1 not brighter than one star of its colour?

## Reproduce
Run `measure.py`, `timing.py` and `context.py` (numpy, scipy, pandas); they need no network. `spectrum_two_stars.py` downloads the LAMOST spectra and also needs astropy.

## Corrections
- 2026-12-23: two periods were not first. Star 3's eclipses were already in Glusman et al. (2026, AJ 171, 146), listed at 4.67 d under its neighbour. Star 2's period was already in Gaia DR4's rotation table, not marked as eclipses. Star 3's orbit is now 3.50177 d only, and SIMBAD has been checked.
- 2026-12-22: first version.
