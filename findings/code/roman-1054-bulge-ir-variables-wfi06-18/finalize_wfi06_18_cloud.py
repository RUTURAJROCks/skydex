"""CLOUD VERSION (2026-12-15) of scripts/finalize_wfi06_18.py. Changes, all made before looking at the final tiers:
  * known-object log = data/known_check_log_1054_wfi06-18_cloud.csv (rerun with Harvard+IDIA VizieR mirrors; the Mac log
    had ~490 errors) plus data/vvv_check_log_1054_wfi06-18_cloud.csv (ESO TAP; VVV_VAR_V2 within 0.5" -> known).
  * Skydex duplicates (data/dup_check_wfi06-18.csv, duplicate == True, rerun against Skydex on 2026-12-15) -> known.
  * VISUAL filled from inspection of all 13 zoom/aligned sheets: WFI06-08 by the main session, WFI09-18 from
    data/visual_flags_wfi09-18.csv (separate inspection pass, same standard as WFI02-05); stamp metrics flag 08-13578.
Original docstring follows.
Final candidate list for WFI06-18, applying the SAME rules as scripts/finalize_wfi02_05.py (set after the WFI02-05
adversarial review, findings-drafts/SKEPTIC_REVIEW_wfi02-05.md). Rules:
  known    : in-field catalogued variable recovered blind (status 'known (canary)'), or a variable-catalogue match from the
             canaried checks: VSX within 1", VVV_VAR_V2 within 0.5", OGLE II/213 or Dong+2017 within their radii, or Gaia DR4
             phot_variable_flag VARIABLE / any gaiadr4.vari_* row (scripts/gaia_dr4_check_wfi06_18.py)  -> known, not claimed
  pixel    : fails the pixel test at both radii -> removed; at one radius only -> lower-confidence
  edge     : min distance to a detector edge over the night < 25 px (20 px + ~5 px dither throw) -> lower-confidence
  dropout  : two or more visit groups missing, or too few dither pairs for the dither test  -> lower-confidence
  neighbour: neighbour test not run (no neighbour with >= 30 points) -> L4 reference catalogue searched within 3"; a source
             more than 3x brighter within 2" -> lower-confidence
  near-cut : WFI02-05 demoted one named star (27743) for failing three ways (near the cut, an interleaved half and a marginal
             pixel ratio). Generalised here (disclosed): eta within 5% of the detector cut AND failing an interleaved half AND
             pixel fmin < 0.6 -> lower-confidence
  visual   : inspection of data/stamps_1054_wfiNN/zoom_sheet.png (and aligned_sheet.png); stars listed in VISUAL below
  vet flags: any vet.py flag (all 36 'review' rows carry 'dither') -> lower-confidence
Inputs: data/vetted_all_1054_wfi06-18.csv, split_half_1054_wfi06-18.csv, gaia_dr4_check_wfi06-18.csv,
known_check_log_1054_wfi06-18.csv, lightcurves_*_sat, group_control_*. Output: data/final_wfi06-18.csv"""
import re, sys
import numpy as np, pandas as pd
sys.path.insert(0, "."); from roman_agent import data
CUTS = {"06": 0.465}   # others filled from data/fresh_permutations_1054_wfi06-18.txt
for line in open("data/fresh_permutations_1054_wfi06-18.txt"):
    m = re.match(r"WFI(\d\d):.* cut ([0-9.]+) ", line)
    if m: CUTS[m.group(1)] = float(m.group(2))
VISUAL = {("06", 17014): "detector glow / background gradient", ("06", 14075): "crowded, neighbour light on target",
          ("08", 13578): "stamp truncated at detector edge (stamp metrics)",
          ("08", 19037): "noisy background", ("08", 23605): "noisy background"}
import os
if os.path.exists("data/visual_flags_wfi09-18.csv"):
    for r in pd.read_csv("data/visual_flags_wfi09-18.csv", dtype={"det": str}).itertuples():
        VISUAL[(str(r.det).zfill(2), int(r.star))] = r.flag
V = pd.read_csv("data/vetted_all_1054_wfi06-18.csv", dtype={"det": str}); V["det"] = V.det.str.zfill(2)
S = pd.read_csv("data/split_half_1054_wfi06-18.csv", dtype={"det": str}); S["det"] = S.det.str.zfill(2)
V = V.merge(S[["det", "star", "both"]].rename(columns={"both": "split_half_both"}), on=["det", "star"], how="left")
G4 = pd.read_csv("data/gaia_dr4_check_wfi06-18.csv", dtype={"det": str})
assert G4.canary.iloc[0].startswith("ok"), "Gaia DR4 canary failed"
G4 = G4[G4.star != "02-1527"].rename(columns={"star": "id"})
vcols = [c for c in ("vari_summary", "vari_classifier_result", "vari_eclipsing_binary") if c in G4 and G4[c].dtype == bool]
G4["dr4_known"] = G4.var_flag.eq("VARIABLE") | G4[vcols].any(axis=1)
V = V.merge(G4[["id", "dr4_source_id", "var_flag", "dr4_known", "status"] + vcols].rename(columns={"status": "dr4_status"}), on="id", how="left")
L = pd.concat([pd.read_csv("data/known_check_log_1054_wfi06-18_cloud.csv"),
               pd.read_csv("data/vvv_check_log_1054_wfi06-18_cloud.csv")], ignore_index=True)
DUP = pd.read_csv("data/dup_check_wfi06-18.csv"); DUP = DUP[DUP.duplicate == True]
def known_cat(i):
    l = L[(L.star.astype(str) == i) & (L.status == "match")]; out = []
    for r in l.itertuples():
        if r.service == "vsx": out.append("VSX: " + str(r.detail))
        elif r.service.startswith(("VVV variable", "OGLE", "Dong")): out.append(f"{r.service}: {r.detail}")
    for r in DUP[DUP.star.astype(str) == i].itertuples(): out.append(f"already on Skydex: {r.source} ({r.sep_arcsec}\")")
    return "; ".join(dict.fromkeys(out))
V["catalog_known"] = V.id.map(known_cat)
V["errors"] = V.id.map(lambda i: ",".join(sorted(set(L[(L.star.astype(str) == i) & (L.status == "error")].service))))
rows = []
for det in sorted(V.det.unique()):
    lc = pd.read_parquet(f"data/lightcurves_1054_wfi{det}_sat.parquet", columns=["exposure", "start", "star", "x_psf", "y_psf", "psf_flux"])
    e = lc.groupby("exposure").start.min().sort_values(); G = pd.Series(((e.diff().dt.total_seconds().fillna(0) > 600).cumsum()).values, index=e.index)
    ref_exp = e.index[0]
    cat = pd.read_parquet(data.fetch(f"roman/public/1054/L4/{ref_exp}_cat.parquet"),
                          columns=["ra", "dec", "psf_flux", "image_flags", "psf_flags", "warning_flags"])
    for r in V[V.det == det].itertuples():
        g = lc[lc.star == r.star]
        edge = float(np.min([g.x_psf.min(), g.y_psf.min(), 4087 - g.x_psf.max(), 4087 - g.y_psf.max()]))
        missing = sorted(set(range(10)) - set(G.reindex(g.exposure).values))
        nb = {}
        if r.nb_corr_max == 0 or pd.isna(r.dither_r):
            d = np.hypot((cat.ra - r.ra) * np.cos(np.radians(r.dec)), cat.dec - r.dec) * 3600
            m = cat[(d > 0.15) & (d < 3)].assign(sep=d[(d > 0.15) & (d < 3)]).sort_values("sep")
            fl = g.psf_flux.median()
            nb = dict(l4_nb_within3=len(m), l4_nb_nearest_sep=round(float(m.sep.iloc[0]), 2) if len(m) else np.nan,
                      l4_nb_brightest_ratio=round(float(m.psf_flux.max() / fl), 2) if len(m) else np.nan,
                      l4_bright_within2=int(((m.sep < 2) & (m.psf_flux > 3 * fl)).sum()),
                      l4_nb_flagged=int(((m.psf_flags != 0) | (m.image_flags & 2 > 0)).sum()) if len(m) else 0)
        rows.append(dict(det=det, star=r.star, edge_px=round(edge, 1), missing_groups=",".join(map(str, missing)), **nb))
    for p in data.ROOT.joinpath("cache").glob(f"*{ref_exp}_cat.parquet"): p.unlink()
F = V.merge(pd.DataFrame(rows), on=["det", "star"])
F["cut"] = F.det.map(CUTS)
F["near_cut"] = F.eta > 0.95 * F.cut
F["neighbour_test"] = np.where(F.nb_corr_max == 0, "not tested (no neighbour with >= 30 points)", "done")
F["dither_test"] = np.where(F.dither_r.isna(), "not tested (< 4 dither pairs)", "done")
F["pixel_fmin"] = np.minimum(F.pixel_ratio_r2 - 1, F.pixel_ratio_r3 - 1) / (F.catalog_ratio - 1)
reasons = []
for r in F.itertuples():
    why = []
    if r.status == "known (canary)": reasons.append("known: in-field catalogued variable recovered blind (data/canaries_1054.csv)"); continue
    if r.dr4_known == True: reasons.append(f"known: Gaia DR4 {int(r.dr4_source_id)} phot_variable_flag {r.var_flag} / vari tables"); continue
    if r.catalog_known: reasons.append("known: " + r.catalog_known); continue
    if pd.isna(r.pixel_pass): reasons.append("unvetted: no pixel check"); continue
    half = 0.5 * (r.catalog_ratio - 1)
    fail2, fail3 = (r.pixel_ratio_r2 - 1) < half, (r.pixel_ratio_r3 - 1) < half
    if fail2 and fail3: reasons.append("removed: pixel test fails at both radii"); continue
    if (r.det, r.star) in VISUAL and VISUAL[(r.det, r.star)].startswith("REMOVE"): reasons.append("removed: visual: " + VISUAL[(r.det, r.star)][7:]); continue
    if fail2 or fail3: why.append(f"pixel test fails at r = {2 if fail2 else 3} px only")
    if r.edge_px < 25: why.append(f"edge {r.edge_px:.0f} px")
    if r.missing_groups.count(",") >= 1 or r.dither_test != "done": why.append(f"dropouts (missing groups {r.missing_groups or 'none'}; dither {r.dither_test})")
    if r.neighbour_test != "done" and getattr(r, "l4_bright_within2", 0) and r.l4_bright_within2 > 0: why.append("untested neighbour > 3x brighter within 2 arcsec")
    if r.near_cut and r.split_half_both == False and r.pixel_fmin < 0.6: why.append("near cut + split half + marginal pixel")
    if (r.det, r.star) in VISUAL: why.append("visual: " + VISUAL[(r.det, r.star)])
    if isinstance(r.flags, str) and r.flags: why.append(r.flags)
    reasons.append(("lower-confidence: " + "; ".join(why)) if why else "strong")
F["final"] = reasons
# Post-review demotions (findings-drafts/SKEPTIC_REVIEW_wfi06-18.md, 2026-12-16), made AFTER seeing the results: both are
# saturated in Roman and scored non-variable by Gaia DR4 although DR4 detects variables this faint in the field.
POST_REVIEW = {("09", 7820): "saturated in 35 of 35 exposures; Gaia DR4 scores non-variable (0.029, 298 obs) (post-review demotion)",
               ("11", 2842): "saturated in 23 of 35 exposures (the plateau); Gaia DR4 scores non-variable (0.0006, 75 obs) (post-review demotion)"}
for (d_, s_), why in POST_REVIEW.items():
    m = (F.det == d_) & (F.star == s_); assert m.sum() == 1 and F.loc[m, "final"].iloc[0] == "strong"
    F.loc[m, "final"] = "lower-confidence: " + why
F["tier"] = F.final.str.split(":").str[0]
F.to_csv("data/final_wfi06-18_cloud.csv", index=False)
print(F.tier.value_counts().to_dict())
print(pd.crosstab(F.det, F.tier, margins=True))
print(F[F.tier != "strong"][["id", "final"]].to_string(index=False))
print(F[F.neighbour_test != "done"][["id", "tier", "l4_nb_within3", "l4_nb_nearest_sep", "l4_nb_brightest_ratio", "l4_nb_flagged"]].to_string(index=False))
