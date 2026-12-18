"""Recompute every claimed (strong) candidate's statistics from lightcurves.csv and candidates.csv (numpy + pandas only).
Run from the repository root:  python3 findings/code/roman-1054-bulge-ir-variables-wfi06-18/recompute.py

Per star: 5-95% amplitude, von Neumann eta, whether eta is below its detector's group-shuffle cut, and the fraction of
1,000 visit-group shuffles (10 groups of 5,5,5,5,5,2,2,2,2,2 exposures permuted as blocks) with eta at least as low.
Detector cuts were each set to give <= 1.0 false positive per permutation over that detector's field (20 permutations);
100 fresh permutations per detector give about 18.6 in total (false_positives_fresh_permutations.txt).
Only the strong tier's light curves are attached; field-wide controls need every star on each detector (see Reproduce)."""
import pathlib
import numpy as np
import pandas as pd

here = pathlib.Path(__file__).parent
CUT = {'06': 0.465, '07': 0.445, '08': 0.34, '09': 0.49, '10': 0.455, '11': 0.395, '12': 0.375, '13': 0.475, '14': 0.45, '15': 0.39, '16': 0.41, '17': 0.475, '18': 0.455}
lc = pd.read_csv(here / "lightcurves.csv", dtype={"det": str}).sort_values(["det", "star", "mjd_mid"])
cand = pd.read_csv(here / "candidates.csv", dtype={"det": str}).set_index(["det", "star"])
rng = np.random.default_rng(42)


def eta(m):
    return np.mean(np.diff(m) ** 2) / np.var(m)


rows = []
for det, d in lc.groupby("det"):
    t = np.sort(d.mjd_mid.unique()); grp = np.r_[0, np.cumsum(np.diff(t) * 24 > 10 / 60)]
    gmap = dict(zip(t, grp))
    for star, s in d.groupby("star"):
        m = s.mag_cal.to_numpy(); g = s.mjd_mid.map(gmap).to_numpy()
        blocks = [np.where(g == k)[0] for k in np.unique(g)]
        e = eta(m)
        sh = [eta(m[np.concatenate([blocks[i] for i in rng.permutation(len(blocks))])]) for _ in range(1000)]
        rows.append(dict(det=det, star=star, n=len(m), amp_5_95=np.subtract(*np.percentile(m, [95, 5])), eta=e,
                         below_cut=e < CUT[det], frac_group_shuffles_as_low=np.mean(np.array(sh) <= e),
                         tier=cand.loc[(det, star), "tier"]))
R = pd.DataFrame(rows)
print(R.round(4).to_string(index=False))
print("\nmax |eta - candidates.csv|:", float(np.max(np.abs(R.set_index(["det", "star"]).eta - cand.loc[R.set_index(["det", "star"]).index].eta_vonneumann))))
print("all below cut:", bool(R.below_cut.all()), "| claimed (strong):", int((R.tier == "strong").sum()), "of", len(cand), "rows in candidates.csv")
print("largest per-star group-shuffle fraction among claimed:", R.frac_group_shuffles_as_low.max())
