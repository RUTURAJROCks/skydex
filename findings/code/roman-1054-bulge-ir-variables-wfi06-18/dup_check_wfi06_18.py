"""Cross-detector and published-entry duplicate check for the WFI06-18 candidates.
 1. Same sky position (< 0.3") appearing twice among the 193 WFI06-18 candidates (and pairs < 1" listed).
 2. Against the published WFI01 and WFI02-05 candidate lists (findings-drafts/code/roman-1054-bulge-ir-variables*/candidates.csv).
 3. Against every Skydex entry on upstream/main whose text or code mentions Roman program 1054 (read-only `git show` in the
    clone given as argv[1]; nothing is committed or pushed). Positions are harvested from: front-matter coords, CSV/PSV
    tables with ra/dec columns, decimal (ra, dec) pairs in any text file in the bulge box, and J-names (JHHMMSS.s-DDMMSS).
Usage: python scripts/dup_check_wfi06_18.py <skydex clone> -> data/dup_check_wfi06-18.csv"""
import io, re, subprocess, sys, numpy as np, pandas as pd
SKY = sys.argv[1]
C = pd.read_csv("data/candidates_1054_wfi06-18.csv", dtype={"det": str})
def git(*a): return subprocess.run(["git", "-C", SKY, *a], capture_output=True, text=True).stdout
def sep(ra1, de1, ra2, de2): return np.hypot((ra1 - ra2) * np.cos(np.radians(de1)), de1 - de2) * 3600
rows = []
# 1. internal
X = C[["star", "ra", "dec"]].to_numpy()
for i in range(len(X)):
    for j in range(i + 1, len(X)):
        s = sep(X[i][1], X[i][2], X[j][1], X[j][2])
        if s < 1: rows.append(dict(star=X[i][0], other=X[j][0], source="WFI06-18 internal", sep_arcsec=round(s, 3)))
print("internal pairs < 1\":", sum(r["source"] == "WFI06-18 internal" for r in rows))
# 2. published WFI01-05 lists
P = []
for f, tag in (("findings-drafts/code/roman-1054-bulge-ir-variables/candidates.csv", "WFI01"),
               ("findings-drafts/code/roman-1054-bulge-ir-variables-wfi02-05/candidates.csv", "WFI02-05")):
    p = pd.read_csv(f, dtype={"det": str}); p["det"] = p.get("det", pd.Series(["01"] * len(p))).fillna("01")
    P.append(pd.DataFrame(dict(ref=tag + ":" + p.det.astype(str) + "-" + p.star.astype(str), ra=p.ra, dec=p.dec, source="published " + tag)))
P = pd.concat(P); print("published WFI01-05 rows:", len(P))
# 3. Skydex entries mentioning 1054
git("fetch", "--depth", "1", "upstream", "main")
files = git("ls-tree", "-r", "--name-only", "upstream/main", "findings").split("\n")
mds = [f for f in files if f.endswith(".md") and f.count("/") == 1]
ids = [m[len("findings/"):-3] for m in mds if "1054" in git("show", f"upstream/main:{m}")]
print("Skydex entries mentioning 1054:", len(ids))
S = []
pair = re.compile(r"(26[5-9]\.\d{3,})[\s,;|:'\"\]\[a-z_=]{1,30}?(-(?:2[89]|30)\.\d{3,})")
jn = re.compile(r"J(17)(\d{2})(\d{2}(?:\.\d+)?)([+-])(\d{2})(\d{2})(\d{2}(?:\.\d+)?)")
for i in ids:
    paths = [f"findings/{i}.md"] + [f for f in files if f.startswith(f"findings/code/{i}/") or f.startswith(f"findings/followups/{i}/")]
    for p in paths:
        if not re.search(r"\.(md|csv|psv|tsv|txt|json|py)$", p): continue
        t = git("show", f"upstream/main:{p}")
        if len(t) > 5_000_000: continue
        got = 0
        if p.endswith((".csv", ".psv", ".tsv")):
            try:
                d = pd.read_csv(io.StringIO(t), sep="|" if p.endswith(".psv") else ("\t" if p.endswith(".tsv") else ","), low_memory=False)
                lc = {c.lower().strip(): c for c in d.columns}
                rc = next((lc[k] for k in ("ra", "ra_deg", "raj2000", "ra_icrs", "ra_roman") if k in lc), None)
                dc = next((lc[k] for k in ("dec", "dec_deg", "dej2000", "de_icrs", "dec_roman", "de") if k in lc), None)
                if rc and dc:
                    d = d[[rc, dc]].apply(pd.to_numeric, errors="coerce").dropna()
                    d = d[(d[rc].between(265, 269.5)) & (d[dc].between(-31, -27))].drop_duplicates()
                    for a, b in d.to_numpy(): S.append((i, p, a, b)); got += 1
            except Exception:
                pass
        if not got:
            for a, b in pair.findall(t): S.append((i, p, float(a), float(b)))
        for h, m, s, sg, dd, dm, ds in jn.findall(t):
            ra = 15 * (int(h) + int(m) / 60 + float(s) / 3600); de = -(int(dd) + int(dm) / 60 + float(ds) / 3600) if sg == "-" else (int(dd) + int(dm) / 60 + float(ds) / 3600)
            if 265 < ra < 269.5 and -31 < de < -27: S.append((i, p + " (J-name)", ra, de))
S = pd.DataFrame(S, columns=["entry", "file", "ra", "dec"]).drop_duplicates(["entry", "ra", "dec"])
print("Skydex bulge positions harvested:", len(S), "from", S.entry.nunique(), "entries:", sorted(S.entry.unique()))
S.to_csv("data/skydex_1054_positions_cloud.csv", index=False)
ref = pd.concat([P, pd.DataFrame(dict(ref=S.entry + ":" + S.file, ra=S.ra, dec=S.dec, source="Skydex " + S.entry))])
for r in C.itertuples():
    d = sep(r.ra, r.dec, ref.ra.to_numpy(), ref.dec.to_numpy())
    for k in np.where(d < 1.5)[0]:
        rows.append(dict(star=r.star, other=ref.ref.iloc[k], source=ref.source.iloc[k], sep_arcsec=round(float(d[k]), 3)))
R = pd.DataFrame(rows, columns=["star", "other", "source", "sep_arcsec"]).sort_values(["star", "sep_arcsec"])
R["duplicate"] = R.sep_arcsec < 0.3
R.to_csv("data/dup_check_wfi06-18.csv", index=False)
print(R.to_string(index=False) if len(R) else "no matches within 1.5\"")
