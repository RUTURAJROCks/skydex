"""Print the viewer_data plot series (phase at 2P, per filter) for the draft front matter."""
import pandas as pd
L = pd.read_csv("findings-drafts/code/roman-1007-kepler-field-1p96h-eclipsing-binary/lightcurve_R1007-01.csv")
P = 1.95582; t0 = pd.Timestamp("2026-11-14 13:24:32.9")
L["ph2"] = (((pd.to_datetime(L.t) - t0).dt.total_seconds() / 3600 / (2 * P)) + 0.25) % 1 - 0.25
cols = ["#440154", "#46327e", "#365c8d", "#277f8e", "#1fa187", "#4ac16d", "#a0da39", "#e3c800"]
for c, (f, b) in zip(cols, L.groupby("filt")):
    print(f'    - label: "{f.upper()} · {len(b)} exposures"\n      color: "{c}"\n      style: points\n      points:')
    for r in b.sort_values("ph2").itertuples(): print(f"      - [{r.ph2:.4f}, {r.dmag:.4f}]")
