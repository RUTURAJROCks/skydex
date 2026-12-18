"""Run the WFI01 pipeline on another detector of the same 35-exposure F146 night (program 1054, 2026-09-29/30).
Takes WFI01's exposure keys, swaps the detector, then: timeline -> reduce -> match (sat tier) -> variability ->
group_control. Deletes the reduced per-exposure catalogs afterwards (keeps lightcurves, varstats, group_control).
Usage: python scripts/run_detector.py 02 [03 ...]"""
import subprocess, sys, shutil
import pandas as pd
sys.path.insert(0, ".")
from roman_agent import scout
sel01 = pd.read_csv("data/reduced_1054_wfi01/_selection.csv")
for det in sys.argv[1:]:
    tl_path = f"data/timeline_1054_wfi{det}.csv"
    try:
        tl = pd.read_csv(tl_path)
    except FileNotFoundError:
        subprocess.run(["uv", "run", "python", "scripts/timeline.py", "1054", det], check=True, capture_output=True); tl = pd.read_csv(tl_path)
    keys = set(sel01.key.str.replace("_wfi01_", f"_wfi{det}_"))
    sel = tl[tl.key.isin(keys)]
    print(f"WFI{det}: {len(sel)} of {len(keys)} exposures found", flush=True)
    if len(sel) < 30:
        continue
    scout.reduce("1054", det, sel.ra.median(), sel.dec.median(), "F146", tol_deg=0.01)
    for mod, extra in (("roman_agent.scout", ["match", "1054", det, "sat"]), ("roman_agent.variability", ["1054", det, "sat"]),
                       ("roman_agent.group_control", ["1054", det, "sat"])):
        args = ["uv", "run", "python", "-m", mod] + (extra if mod != "roman_agent.scout" else extra)
        out = subprocess.run(args, capture_output=True, text=True)
        print("\n".join(l for l in out.stdout.splitlines()[-6:]), out.stderr[-500:] if out.returncode else "", flush=True)
    shutil.rmtree(f"data/reduced_1054_wfi{det}", ignore_errors=True)
