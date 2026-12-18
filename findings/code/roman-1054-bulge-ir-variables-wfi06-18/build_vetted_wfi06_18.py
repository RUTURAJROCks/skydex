"""Combine vet.py output and the pixel check for WFI06-18 into data/vetted_all_1054_wfi06-18.csv, the equivalent of
data/vetted_all_1054_wfi01-05.csv. Status rule (inferred from the WFI01-05 file, where it holds for all 108 rows):
  known (canary) : an in-field catalogued variable recovered blind (data/canaries_1054.csv, pass_group_cut, sep < 0.3")
  strong         : vet verdict ok and pixel test passes
  lower-confidence: otherwise
Rows without a pixel check (if pixcheck could not run for a detector) get pixel_pass = NaN and status 'no pixel check'.
Usage: python scripts/build_vetted_wfi06_18.py"""
import pathlib, numpy as np, pandas as pd
C = pd.read_csv("data/canaries_1054.csv", dtype={"det": str}); C["det"] = C.det.str.zfill(2)
C = C[(C.pass_group_cut == True) & (C.sep_arcsec < 0.3)]
known = set(zip(C.det, C.roman_star.astype(int)))
out = []
for d in range(6, 19):
    det = f"{d:02d}"
    v = pd.read_csv(f"data/vet_1054_wfi{det}.csv")
    p = pathlib.Path(f"data/pixcheck_1054_wfi{det}.csv")
    if p.exists():
        v = v.merge(pd.read_csv(p), on="star", how="left")
    else:
        for c in ("catalog_ratio", "pixel_ratio_r2", "pixel_ratio_r3", "pixel_pass"): v[c] = np.nan
    v["det"] = det; v["id"] = det + "-" + v.star.astype(str)
    v["known"] = [(det, int(s)) in known for s in v.star]
    out.append(v)
V = pd.concat(out, ignore_index=True)
V["status"] = np.where(V.known, "known (canary)", np.where(V.pixel_pass.isna(), "no pixel check",
              np.where((V.verdict == "ok") & (V.pixel_pass == True), "strong", "lower-confidence")))
V.to_csv("data/vetted_all_1054_wfi06-18.csv", index=False)
print(len(V), V.status.value_counts().to_dict()); print(pd.crosstab(V.det, V.status))
