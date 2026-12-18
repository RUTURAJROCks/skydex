---
id: roman-1007-kepler-field-1p96h-eclipsing-binary
name: "A Faint Red Eclipsing Binary in the Kepler Field with 0.55-mag Eclipses Every 1.956 h, Found in Roman Commissioning Data"
short_description: "A faint red star in the Kepler field dims by 0.55 mag every 1.956 h, seen in all 8 Roman filters"
claim: "Roman WFI program 1007 (Kepler field, 2026-11-14/15) shows R1007-01 (RA 294.19050, Dec +46.32251; AB 20.4 at 1.6 um, no Gaia source) fading by 0.50-0.59 mag in 18-min eclipses that repeat 7 times on P = 1.95582 +- 0.00047 h across all 8 filters (0.6-2.1 um), confirmed in the L2 pixels, with a flat light curve between eclipses; it is in no catalogue checked, and the true period may be 3.9116 h if alternate eclipses differ."
claim_type: new discovery
status: candidate
kind: eclipsing-binary-candidate
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-15"
viewer: data-plot

images:
  cutouts:
    - src: findings/assets/roman-1007-kepler-field-1p96h-eclipsing-binary/cutout.webp
      label: "R1007-01 out of eclipse · Roman WFI01 F087 L2 image · 2026-11-15 00:48 UTC"
    - src: findings/assets/roman-1007-kepler-field-1p96h-eclipsing-binary/stamps_in_out.webp
      label: "Out of eclipse, in eclipse and difference · two F087 pairs, same stretch per row"
    - src: findings/assets/roman-1007-kepler-field-1p96h-eclipsing-binary/lightcurve_fold.webp
      label: "All 434 points: time series, folded on 1.956 h and on 3.912 h"
  cutout_label: "Roman WFI F087 (WFI01), detector frame, not rotated · 25 × 25 native 0.11″ pixels"
  crosshair: [0.50, 0.50]
  fov_arcsec: 2.75
  scale_label: "2.75″ across"

coords:
  ra_deg: 294.190497
  dec_deg: 46.322512
  epoch_mjd: 61358.84

identifiers:
  - "R1007-01 (this work; Roman program 1007 candidate list)"
  - "Pan-STARRS1 DR2 163582941904717751 at 0.43″ (stack r 23.77 ± 0.29, i 21.74, z 21.37, y 20.86; one single-epoch r = 20.42 detection)"
  - "CatWISE2020 source at 1.2″ (W1 16.8, blended in WISE's 6″ beam)"

summary_rows:
  - label: period
    value: "1.95582 h (0.081492 d)"
    dim: "± 0.00047 h from 7 eclipse times · or 3.9116 h if alternate eclipses are a primary and a secondary"
  - label: eclipse
    value: "depth 0.50–0.59 mag · FWHM 17–19 min · flat between eclipses (rms 0.030 mag)"
    dim: "six eclipses each lie within one filter block (F213, F062, F106, F184, F146, F087); the fourth has ingress in F129, minimum and egress in F158"
  - label: ephemeris
    value: "T0 = BJD_TDB 2461359.0596 (mid-exposure) · O−C ≤ 0.22 min"
    dim: "± 0.1 min statistical; = 2026-11-14 13:24:32.9 UTC at exposure start, spacecraft time · χ²/dof = 0.45"
  - label: brightness
    value: "AB 23.2 (F062), 21.3 (F087), 20.7 (F106), 20.5 (F129), 20.4 (F158), 20.5 (F213)"
    dim: "L4 kron_abmag, out of eclipse · very red in the optical, flat in the near-IR"
  - label: pixel check
    value: "L2 aperture flux ratio out/in 1.75 vs catalog 1.75 (F087 pair) · 3 of 3 pairs pass"
    dim: "aperture r = 2 and 3 px, sky annulus 6–10 px"
  - label: not listed in
    value: "SIMBAD · AAVSO VSX · Gaia DR3 · Gaia DR4 · Kepler Input Catalog · Kepler target data · ZTF"
    dim: "each path returned a canary (2026-12-13 / 2026-12-15) · the star (PS1 r ≈ 23.8) is below the limits of KIC, Kepler, ZTF and Gaia, so their non-listing is expected"
  - label: data
    value: "Roman WFI program 1007 (WFI Bandpass Uniformity, commissioning) · 8 filters · 6 detectors"
    dim: "2026-11-14 12:23 to 2026-11-15 01:55 UTC · public AWS open data"

viewer_data:
  export_pill: "1.956-h eclipsing binary candidate in the Kepler field · Roman WFI program 1007"
  plot:
    mode: phase
    title: "R1007-01 folded on 2P = 3.9116 h (both eclipses shown), all 8 Roman filters"
    x_label: "Phase at 3.9116 h (0 and 0.5 = eclipses)"
    y_label: "Δmag from each filter's median"
    invert_y: true
    y_ref: 0.0
    legend_pos: bottom-right
    series:
    - label: "F062 · 56 exposures"
      color: "#440154"
      style: points
      points:
      - [0.1799, -0.1165]
      - [0.1857, -0.0505]
      - [0.1915, -0.1500]
      - [0.1974, -0.0566]
      - [0.2054, -0.0492]
      - [0.2113, -0.0961]
      - [0.2171, -0.0997]
      - [0.2229, 0.0056]
      - [0.2312, -0.0751]
      - [0.2370, -0.0951]
      - [0.2429, -0.1036]
      - [0.2487, -0.0965]
      - [0.2570, -0.1160]
      - [0.2628, -0.0621]
      - [0.2686, -0.1762]
      - [0.2745, -0.0922]
      - [0.2828, -0.1365]
      - [0.2886, -0.1083]
      - [0.2944, -0.1194]
      - [0.3003, -0.1153]
      - [0.3601, -0.1371]
      - [0.3660, -0.1366]
      - [0.3718, -0.0386]
      - [0.3776, -0.0138]
      - [0.3859, -0.0829]
      - [0.3918, 0.0527]
      - [0.3976, -0.0593]
      - [0.4034, 0.0708]
      - [0.4117, -0.0010]
      - [0.4175, -0.1004]
      - [0.4234, 0.0537]
      - [0.4292, 0.0362]
      - [0.4377, 0.1044]
      - [0.4435, 0.1409]
      - [0.4494, 0.1242]
      - [0.4552, 0.1953]
      - [0.4635, 0.2299]
      - [0.4693, 0.3583]
      - [0.4751, 0.3126]
      - [0.4810, 0.4280]
      - [0.4896, 0.6041]
      - [0.4954, 0.5041]
      - [0.5012, 0.5389]
      - [0.5071, 0.4936]
      - [0.5154, 0.5008]
      - [0.5212, 0.4761]
      - [0.5270, 0.2456]
      - [0.5329, 0.2752]
      - [0.5412, 0.2823]
      - [0.5470, 0.2140]
      - [0.5528, 0.2006]
      - [0.5587, 0.1203]
      - [0.5670, 0.0762]
      - [0.5728, 0.0010]
      - [0.5786, -0.0349]
      - [0.5844, 0.0817]
    - label: "F087 · 52 exposures"
      color: "#46327e"
      style: points
      points:
      - [-0.2072, -0.0308]
      - [-0.2014, -0.0180]
      - [-0.1956, -0.0393]
      - [-0.1898, -0.0317]
      - [-0.1815, -0.0201]
      - [-0.1756, -0.0622]
      - [-0.1698, -0.0151]
      - [-0.1640, -0.0136]
      - [-0.1557, -0.0408]
      - [-0.1499, 0.0073]
      - [-0.1440, -0.0394]
      - [-0.1382, -0.0086]
      - [-0.1299, 0.0153]
      - [-0.1241, 0.0140]
      - [-0.1183, -0.0196]
      - [-0.1124, 0.0029]
      - [-0.1041, -0.0079]
      - [-0.0983, -0.0352]
      - [-0.0925, 0.0101]
      - [-0.0867, 0.0200]
      - [-0.0518, 0.1480]
      - [-0.0460, 0.2197]
      - [-0.0402, 0.2509]
      - [-0.0343, 0.3305]
      - [-0.0258, 0.3852]
      - [-0.0200, 0.4123]
      - [-0.0142, 0.5181]
      - [-0.0083, 0.5375]
      - [-0.0003, 0.6324]
      - [0.0056, 0.5886]
      - [0.0114, 0.5644]
      - [0.0172, 0.5048]
      - [0.0253, 0.3556]
      - [0.0311, 0.3080]
      - [0.0369, 0.2444]
      - [0.0428, 0.2504]
      - [0.0511, 0.1269]
      - [0.0569, 0.0971]
      - [0.0627, 0.0781]
      - [0.0686, 0.0233]
      - [0.1031, -0.0233]
      - [0.1089, -0.0533]
      - [0.1148, -0.0029]
      - [0.1206, -0.0063]
      - [0.1549, -0.0406]
      - [0.1608, -0.0453]
      - [0.1666, -0.0364]
      - [0.1724, -0.0589]
      - [0.1807, -0.0351]
      - [0.1866, -0.0495]
      - [0.1924, -0.0751]
      - [0.1982, -0.0464]
    - label: "F106 · 49 exposures"
      color: "#365c8d"
      style: points
      points:
      - [-0.1998, -0.0107]
      - [-0.1940, -0.0095]
      - [-0.1882, -0.0576]
      - [-0.1823, -0.0083]
      - [-0.1682, -0.0274]
      - [-0.1482, 0.0000]
      - [-0.1424, -0.0318]
      - [-0.1366, -0.0055]
      - [-0.1308, -0.0326]
      - [-0.1222, -0.0164]
      - [-0.1164, 0.0198]
      - [-0.1106, -0.0048]
      - [-0.1048, 0.0208]
      - [-0.0702, 0.0481]
      - [-0.0643, 0.0392]
      - [-0.0585, 0.0938]
      - [-0.0527, 0.1266]
      - [-0.0444, 0.1979]
      - [-0.0385, 0.2501]
      - [-0.0327, 0.3438]
      - [-0.0269, 0.3809]
      - [-0.0181, 0.4656]
      - [-0.0123, 0.5628]
      - [-0.0064, 0.5593]
      - [-0.0006, 0.5519]
      - [0.0086, 0.5548]
      - [0.0144, 0.5034]
      - [0.0202, 0.4342]
      - [0.0261, 0.3818]
      - [0.6197, -0.0029]
      - [0.6255, 0.0238]
      - [0.6313, 0.0177]
      - [0.6372, 0.0048]
      - [0.6452, 0.0102]
      - [0.6511, -0.0098]
      - [0.6569, -0.0281]
      - [0.6627, -0.0129]
      - [0.6710, 0.0057]
      - [0.6769, -0.0253]
      - [0.6827, -0.0225]
      - [0.6885, -0.0187]
      - [0.6968, 0.0004]
      - [0.7026, -0.0448]
      - [0.7085, -0.0310]
      - [0.7143, -0.0152]
      - [0.7226, -0.0296]
      - [0.7284, -0.0655]
      - [0.7342, -0.0647]
      - [0.7401, -0.0548]
    - label: "F129 · 52 exposures"
      color: "#277f8e"
      style: points
      points:
      - [0.0611, 0.0860]
      - [0.0669, 0.0587]
      - [0.0727, 0.0384]
      - [0.0785, 0.0429]
      - [0.0866, 0.0175]
      - [0.0924, 0.0348]
      - [0.0983, 0.0145]
      - [0.1041, 0.0062]
      - [0.1124, 0.0041]
      - [0.1182, -0.0015]
      - [0.1241, -0.0063]
      - [0.1299, -0.0047]
      - [0.1382, 0.0022]
      - [0.1440, -0.0093]
      - [0.1498, 0.0015]
      - [0.1557, -0.0125]
      - [0.1637, -0.0052]
      - [0.1696, -0.0051]
      - [0.1754, -0.0354]
      - [0.1812, -0.0313]
      - [0.2416, -0.0297]
      - [0.2474, -0.0221]
      - [0.2532, -0.0309]
      - [0.2591, -0.0284]
      - [0.2674, -0.0091]
      - [0.2732, -0.0397]
      - [0.2790, -0.0240]
      - [0.2848, -0.0439]
      - [0.2931, -0.0257]
      - [0.2990, -0.0391]
      - [0.3048, -0.0164]
      - [0.3106, -0.0181]
      - [0.3187, -0.0232]
      - [0.3245, -0.0215]
      - [0.3303, 0.0213]
      - [0.3362, -0.0082]
      - [0.3707, 0.0047]
      - [0.3766, -0.0043]
      - [0.3824, 0.0016]
      - [0.3882, -0.0135]
      - [0.3965, 0.0364]
      - [0.4024, 0.0222]
      - [0.4082, 0.0350]
      - [0.4140, 0.0018]
      - [0.4223, 0.0178]
      - [0.4282, 0.0516]
      - [0.4340, 0.0617]
      - [0.4398, 0.1193]
      - [0.4481, 0.1383]
      - [0.4540, 0.1886]
      - [0.4598, 0.2561]
      - [0.4656, 0.3098]
    - label: "F146 · 50 exposures"
      color: "#1fa187"
      style: points
      points:
      - [-0.2476, -0.0597]
      - [-0.2422, -0.0585]
      - [0.3806, -0.0331]
      - [0.3860, -0.0441]
      - [0.3914, -0.0321]
      - [0.3968, -0.0271]
      - [0.4046, -0.0164]
      - [0.4100, -0.0119]
      - [0.4154, -0.0050]
      - [0.4207, 0.0018]
      - [0.4286, 0.0238]
      - [0.4340, 0.0336]
      - [0.4393, 0.0599]
      - [0.4447, 0.1088]
      - [0.4523, 0.1634]
      - [0.4577, 0.2123]
      - [0.4631, 0.2660]
      - [0.4685, 0.2891]
      - [0.4763, 0.3641]
      - [0.4817, 0.4096]
      - [0.4871, 0.4416]
      - [0.4925, 0.4771]
      - [0.5248, 0.3482]
      - [0.5302, 0.3118]
      - [0.5355, 0.2684]
      - [0.5409, 0.2349]
      - [0.5488, 0.1466]
      - [0.5541, 0.1323]
      - [0.5595, 0.0837]
      - [0.5649, 0.0640]
      - [0.5727, 0.0221]
      - [0.5781, 0.0016]
      - [0.5835, 0.0061]
      - [0.5889, 0.0025]
      - [0.5969, -0.0068]
      - [0.6023, -0.0037]
      - [0.6077, -0.0016]
      - [0.6131, -0.0274]
      - [0.6209, -0.0215]
      - [0.6263, -0.0113]
      - [0.6317, -0.0113]
      - [0.6371, -0.0153]
      - [0.6694, -0.0260]
      - [0.6748, -0.0413]
      - [0.6802, -0.0451]
      - [0.6855, -0.0474]
      - [0.7041, -0.0408]
      - [0.7095, -0.0483]
      - [0.7416, -0.0502]
      - [0.7470, -0.0568]
    - label: "F158 · 60 exposures"
      color: "#4ac16d"
      style: points
      points:
      - [-0.2490, -0.0240]
      - [-0.2407, -0.0360]
      - [-0.2348, -0.0295]
      - [-0.2290, -0.0216]
      - [-0.2232, 0.0009]
      - [-0.2149, -0.0276]
      - [-0.2091, -0.0478]
      - [-0.2032, -0.0169]
      - [-0.1974, -0.0210]
      - [-0.1886, -0.0256]
      - [-0.1828, -0.0283]
      - [-0.1769, -0.0189]
      - [-0.1711, -0.0223]
      - [-0.1628, -0.0039]
      - [-0.1570, -0.0009]
      - [-0.1509, 0.0168]
      - [-0.1451, -0.0225]
      - [-0.1368, 0.0030]
      - [-0.1310, -0.0280]
      - [-0.1252, -0.0313]
      - [-0.1193, -0.0092]
      - [-0.1110, -0.0031]
      - [-0.1052, 0.0230]
      - [-0.0993, 0.0163]
      - [-0.0935, 0.0118]
      - [0.5010, 0.4826]
      - [0.5069, 0.5027]
      - [0.5127, 0.4651]
      - [0.5185, 0.4495]
      - [0.5266, 0.3666]
      - [0.5324, 0.3064]
      - [0.5382, 0.2596]
      - [0.5441, 0.1869]
      - [0.5524, 0.1725]
      - [0.5582, 0.1225]
      - [0.5640, 0.0676]
      - [0.5698, 0.0593]
      - [0.5781, 0.0419]
      - [0.5840, 0.0303]
      - [0.5898, 0.0131]
      - [0.5956, 0.0248]
      - [0.6039, 0.0021]
      - [0.6097, 0.0227]
      - [0.6156, 0.0270]
      - [0.6214, 0.0046]
      - [0.6560, 0.0103]
      - [0.6618, 0.0129]
      - [0.6677, 0.0072]
      - [0.6735, -0.0085]
      - [0.6820, -0.0051]
      - [0.6878, -0.0107]
      - [0.6937, -0.0064]
      - [0.6995, 0.0031]
      - [0.7078, -0.0237]
      - [0.7136, -0.0529]
      - [0.7194, -0.0299]
      - [0.7253, -0.0413]
      - [0.7336, -0.0226]
      - [0.7394, -0.0360]
      - [0.7452, -0.0207]
    - label: "F184 · 59 exposures"
      color: "#a0da39"
      style: points
      points:
      - [-0.0581, 0.1121]
      - [-0.0523, 0.1696]
      - [-0.0464, 0.2109]
      - [-0.0406, 0.2775]
      - [-0.0323, 0.3484]
      - [-0.0265, 0.4191]
      - [-0.0207, 0.4526]
      - [-0.0148, 0.5113]
      - [-0.0065, 0.5638]
      - [-0.0007, 0.5957]
      - [0.0051, 0.5831]
      - [0.0110, 0.5492]
      - [0.0192, 0.4727]
      - [0.0251, 0.4127]
      - [0.0309, 0.3456]
      - [0.0367, 0.3053]
      - [0.0450, 0.2386]
      - [0.0509, 0.1589]
      - [0.0567, 0.1308]
      - [0.0625, 0.1015]
      - [0.0971, 0.0119]
      - [0.1029, -0.0053]
      - [0.1088, 0.0280]
      - [0.1146, 0.0186]
      - [0.1229, 0.0349]
      - [0.1287, 0.0047]
      - [0.1345, 0.0058]
      - [0.1404, -0.0044]
      - [0.1487, -0.0177]
      - [0.1545, -0.0023]
      - [0.1603, -0.0078]
      - [0.1661, 0.0037]
      - [0.1744, -0.0034]
      - [0.1803, -0.0209]
      - [0.1861, -0.0200]
      - [0.1919, -0.0223]
      - [0.2002, -0.0256]
      - [0.2060, -0.0007]
      - [0.2119, -0.0506]
      - [0.2177, -0.0314]
      - [0.2260, -0.0309]
      - [0.2318, -0.0060]
      - [0.2376, -0.0159]
      - [0.2435, -0.0253]
      - [0.2521, -0.0111]
      - [0.2579, -0.0167]
      - [0.2637, 0.0000]
      - [0.2695, -0.0363]
      - [0.2783, -0.0246]
      - [0.2841, -0.0151]
      - [0.2900, -0.0183]
      - [0.2958, -0.0251]
      - [0.3044, -0.0274]
      - [0.3160, -0.0040]
      - [0.3218, -0.0184]
      - [0.3302, -0.0027]
      - [0.3360, 0.0202]
      - [0.3418, 0.0098]
      - [0.3476, -0.0100]
    - label: "F213 · 56 exposures"
      color: "#e3c800"
      style: points
      points:
      - [-0.2478, -0.0127]
      - [-0.2420, -0.0095]
      - [-0.2339, -0.0346]
      - [-0.2281, -0.0136]
      - [-0.2223, -0.0099]
      - [-0.2165, -0.0098]
      - [-0.2082, -0.0262]
      - [-0.2023, -0.0631]
      - [-0.1965, -0.0123]
      - [-0.1907, -0.0191]
      - [-0.1826, -0.0210]
      - [-0.1768, -0.0228]
      - [-0.1710, -0.0268]
      - [-0.1651, -0.0493]
      - [-0.1568, -0.0228]
      - [-0.1510, -0.0118]
      - [-0.1452, -0.0323]
      - [-0.1394, 0.0120]
      - [-0.0792, -0.0022]
      - [-0.0734, 0.0117]
      - [-0.0676, 0.0575]
      - [-0.0618, 0.0566]
      - [-0.0535, 0.1191]
      - [-0.0476, 0.1674]
      - [-0.0418, 0.2274]
      - [-0.0360, 0.2793]
      - [-0.0277, 0.3454]
      - [-0.0219, 0.4121]
      - [-0.0160, 0.4807]
      - [-0.0102, 0.5303]
      - [-0.0019, 0.5657]
      - [0.0039, 0.5318]
      - [0.0097, 0.5375]
      - [0.0156, 0.4764]
      - [0.0239, 0.3919]
      - [0.0297, 0.3206]
      - [0.0355, 0.2524]
      - [0.0413, 0.2141]
      - [0.0499, 0.1677]
      - [0.0558, 0.1026]
      - [0.0616, 0.0973]
      - [0.0674, 0.0788]
      - [0.0757, 0.0157]
      - [0.0816, 0.0376]
      - [0.0874, -0.0312]
      - [0.0932, -0.0160]
      - [0.1016, -0.0163]
      - [0.1074, -0.0033]
      - [0.1132, 0.0022]
      - [0.1190, 0.0244]
      - [0.1273, -0.0386]
      - [0.1332, -0.0126]
      - [0.1390, -0.0141]
      - [0.1448, -0.0336]
      - [0.7405, -0.0412]
      - [0.7463, -0.0255]

reproduce:
  command: "python3 findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_r01_eclipses.py"
  files:
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/lightcurve_R1007-01.csv
      label: "All 434 calibrated points (time, filter, detector, raw and calibrated mag, comparison-star count)"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_r01_eclipses.csv
      label: "Per-eclipse fits: mid-time, depth, FWHM, O−C"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_pixcheck.csv
      label: "L2 pixel check for R1007-01 and five other candidates"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_injection.csv
      label: "Injection-recovery test of the period search"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_r01_sed.csv
      label: "Out-of-eclipse L4 kron_abmag per filter"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_targets.py
      label: "Light-curve extraction from all 9,792 L4 catalogs (fetch + build)"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_periods_cloud.py
      label: "PDM + BLS period search with filter-block shuffle control"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_injection.py
      label: "Injection-recovery canary"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_pixcheck.py
      label: "L2 aperture pixel check"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/p1007_r01_eclipses.py
      label: "Eclipse fits and linear ephemeris"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/make_figures.py
      label: "Figures"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/r01_known_check.py
      label: "Canaried catalogue checks and BJD_TDB conversion"
    - path: findings/code/roman-1007-kepler-field-1p96h-eclipsing-binary/r01_known_check_log.csv
      label: "Known-object check log (2026-12-15)"
  data_inputs: "s3://stpubdata/roman/public/1007/L4/*_cat.parquet (9,792 catalogs) and L2 *_cal.asdf for the pixel check; no login"

credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, WFI commissioning program 1007 (PI S. Casertano)"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks)"

data:
  survey: "Roman Space Telescope WFI commissioning"
  release: "Public L2/L4 products, s3://stpubdata/roman/public/1007/"
  usage_rules: "Public NASA data (AWS Open Data); acknowledge the Roman Space Telescope"

known_check:
  date: "2026-12-15"
  sources: ["SIMBAD 2″", "AAVSO VSX 5″", "Gaia DR3 5″", "Gaia DR4 5″", "Kepler Input Catalog", "Kepler target pixel data", "ZTF", "Pan-STARRS1 DR2 3″", "CatWISE2020 4″", "Skydex entries in the program 1007 footprint"]
  result: "No variable or named object. SIMBAD, VSX, KIC, Kepler data and ZTF were canaried on 2026-12-13; Gaia DR3/DR4, SIMBAD, VSX, Pan-STARRS1 and CatWISE on 2026-12-15 (r01_known_check.py, log attached). Each path first returned a known object. KIC, Kepler, ZTF and Gaia cannot detect a source at r ≈ 23.8, so their non-listing is expected. Only counterparts: a Pan-STARRS1 object at 0.43″ and a blended CatWISE source at 1.2″."

reported_to: "not yet"
---

## Evidence
- **Seven eclipses, one period.** In 13.5 h the star fades seven times. Six of the eclipses lie within one filter block each; the fourth (E3) has its ingress in F129 and its minimum and egress in F158. Each filter block repeats the same detector sequence and lasts about 1.72 h, so the 1.956-h period is not the block length, and the dips run smoothly across detector changes. A Gaussian fit to each eclipse gives mid-times that sit on a straight-line ephemeris, P = 1.95582 ± 0.00047 h, with O−C of 0.22 min or less (χ²/dof = 0.45). A spurious signal would have to keep this phase through eight filters and six detectors.
- **Period-search control.** The PDM and BLS searches give the same period, 1.9541 and 1.9563 h. When whole filter blocks are shuffled in time, 0 of 40 shuffles reach the observed PDM statistic.
- **The method recovers injected signals.** Box eclipses were injected into six quiet light curves from the same data, which keeps the real cadence and noise. Periods of 1.2–2 h were recovered every time, and 67–100% at 3–6 h. This test was added after the long-period catalogued variables (6–9 h) were not recovered, because 13.6 h covers fewer than two of their cycles.
- **The pixels show it.** In the L2 calibrated images, aperture photometry (r = 2 and 3 px) gives out-of-eclipse/in-eclipse flux ratios of 1.75/1.77, 1.68/1.78 and 1.66/1.67. The catalog ratios are 1.75, 1.73 and 1.69. The source is isolated in the stamps, and the difference image is centred on it.
- **Search-wide context.** The variability search behind the candidate list covered about 229,000 star-filter light curves. It gave 79 passes, against about 7.7 expected by chance from visit-group shuffles. R1007-01 passed in all 8 filters, and the six catalogued variables in the field that vary on these timescales were recovered blind (ZTF and BOKS variables).

## Measured
- Position (Roman L4, ICRS): RA 294.190497, Dec +46.322512.
- Out-of-eclipse AB (L4 kron_abmag): F062 23.25, F087 21.27, F106 20.68, F129 20.48, F146 20.54, F158 20.39, F184 20.47, F213 20.53.
- Eclipse depths (mag), E0–E6: F213 0.555 ± 0.011, F062 0.539 ± 0.030, F106 0.566 ± 0.009, F129/F158 0.500 ± 0.009, F184 0.576 ± 0.010, F146 0.503 ± 0.007, F087 0.589 ± 0.014. FWHM 17.1–19.0 min. The minima of E3 and E5 fall in 8.3- and 7.6-min gaps between visits, so their depths are model extrapolations.
- Ephemeris: T0 = BJD_TDB 2461359.0596 (mid-exposure), P = 1.95582 ± 0.00047 h. The light-curve times are exposure starts in UTC from the spacecraft clock (not barycentred): T0 = 2026-11-14 13:24:32.9 UTC ± 0.1 min at exposure start. Mid-exposure is 33.2 s later (66.41-s exposures), and the barycentric correction is −0.43 min. Absolute timing was not checked on a known object.
- Between eclipses the light curve is flat to 0.030 mag rms (0.041 mag including the bright F062 segment; see Left out).
- Pan-STARRS1 DR2 stack at 0.43″: r 23.77 ± 0.29, i 21.74, z 21.37, y 20.86. One single-epoch detection at r = 20.42, 3.3 mag brighter than the stack, could be a flare or an artefact.

## Inferred
- **What it is (judgement, not measured).** The colours point to an M dwarf: very red in the optical (PS1 r − i ≈ 2.0, Roman F062 − F106 ≈ 2.6) and flat in AB through the near-infrared. The PS1 i − z = 0.37 is bluer than expected for M4–M5, so the spectral type is uncertain. A cataclysmic variable or a white dwarf eclipsed by an M dwarf is disfavoured, because those eclipses are strongly chromatic and these depths are nearly the same from 0.6 to 2.1 µm. The flat light curve between eclipses points to a detached system rather than a contact binary.
- **Two readings fit the data.**
  - At P = 3.912 h, the dips are a primary and a secondary eclipse of a near-twin pair of M dwarfs. The odd eclipses average 0.514 mag and the even ones 0.572 mag; with one fixed eclipse shape the difference persists (0.514 against 0.568). This is suggestive only: parity is confounded with filter and with sampling, because the three odd eclipses are the two whose minima fall in gaps (E3, E5) and the noisiest one (E1, F062).
  - At P = 1.956 h, only one eclipse per orbit is seen, from a dark companion that covers about 40% of the star's light. A brown dwarf in front of a late M dwarf would do this. This reading needs the companion to be nearly as large as the star.
- **Geometry.** For about 0.2 + 0.2 M☉ at 3.91 h, the separation is about 0.9 R☉. For two 0.2 R☉ stars that gives an eclipse of about 30 min, consistent with the 18-min FWHM.
- **Distance (rough).** A single M4–M5 dwarf with J(AB) ≈ 20.5 would be about 1–1.5 kpc away. In the twin reading each star is 0.75 mag fainter, which gives about 0.8–1.1 kpc. These are rough estimates with no spectral type.
- Either reading puts it among the shortest-period detached M-dwarf eclipsing systems. This is a candidate until radial velocities or a spectrum confirm it.

## Confidence
- Real astrophysical variability: high, by computation. Seven eclipses on one ephemeris, the pixel check, and the control and injection tests support it.
- Eclipsing-binary nature: high, as a judgement from the shape. The dips are periodic, V-shaped, about 18 min wide, and flat in between.
- Which period, and what the components are: open.

## Left out
- The F062 block just before the second eclipse (about 2–2.6 h into the window) is brighter by 0.1–0.2 mag. This could be a flare (common in M dwarfs and strongest in the bluest band) or a calibration error. It is excluded from the out-of-eclipse rms, but two of its points (2.53 and 2.55 h) lie inside the E1 fit window. Without them the E1 depth is 0.533 mag instead of 0.539.
- Points with fewer than 5 comparison stars (zero point not reliable) were dropped. 434 points remain.
- Pixel-check caveats:
  - In the F062 pair, a second compact source about 5.8 px from the target appears only in the out-of-eclipse frame (likely a cosmic ray). It is outside both apertures, but its wings reach the sky annulus.
  - Both F087 in-eclipse frames show a fixed hot-pixel or persistence feature 12 px from the target, outside the annulus.
  - The two F087 pairs share one out-of-eclipse frame.
- The other candidates from the same search are not claimed here: R1007-02 (2.12 h) and R1007-03 (1.09 h) pass the pixel test but need more work.

## Open questions
- Optical or near-IR spectroscopy for the spectral type, and radial velocities to settle 1.956 h against 3.912 h.
- Deep optical photometry (Keck, GTC, Gemini or LSST-depth imaging) to measure the eclipse depth against wavelength, and to separate primary from secondary eclipses within one filter.
- Later Roman visits to the Kepler field would extend the ephemeris and test for a period change.

## Reproduce
From `roman-agent/` of the author's working repo, with Python 3.12, numpy, pandas, astropy, scipy, asdf and pyarrow:
1. `python p1007_targets.py fetch` streams all 9,792 program-1007 L4 catalogs from `s3://stpubdata/roman/public/1007/L4/` and keeps the rows near the candidates. `python p1007_targets.py build` then calibrates them with up to 200 comparison stars each.
2. `python p1007_periods_cloud.py` runs the period search and the shuffle control. `python p1007_injection.py` runs the injection test. `python p1007_pixcheck.py R1007-01` runs the L2 pixel check.
3. `python p1007_r01_eclipses.py` gives the eclipse fits and the ephemeris. It also runs directly on `lightcurve_R1007-01.csv` once the path is changed.
4. `python r01_known_check.py` reruns the canaried catalogue checks and the BJD conversion. Its SIMBAD and VSX paths use `roman_agent/known.py` from the author's repo, which falls back to the Harvard VizieR mirror.

## Corrections
