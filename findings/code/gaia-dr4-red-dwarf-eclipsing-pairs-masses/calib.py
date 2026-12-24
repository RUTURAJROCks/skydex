"""Calibration on ordinary red dwarfs with real targets' periods and epochs. (a) as observed; (b) the same stars moved like one star of a pair (K 60 km/s),
to see how often a false second star appears. Prints per trial: gain at the right phases, shuffles, second-star gain."""
from fitlib import *; import pandas as pd, sys; from concurrent.futures import ProcessPoolExecutor
m = pd.read_csv(ROOT + "/data/cat/sampleA.csv").sort_values("rvs_spec_sig_to_noise", ascending=False); m = m[m.P >= .6].head(40)
def trial(a):
    s, col, j = a; rng = np.random.default_rng([j, s % 2**31]); t, F, E = spectra(s); o = []; T = templates()[near(col, 1)[0]][1]; PP = prepare(F, E, T); fx = one_fixed(PP); eph = m.iloc[rng.choice(len(m), 3, replace=False)]
    for P, T0 in zip(eph.P, eph.T0):
        sn = np.sin(2 * np.pi * (t - T0 - 2457000) / P); g0 = fx[1]; gs = (g0 - 40, g0 - 20, g0, g0 + 20, g0 + 40); b, x = search(PP, sn, gs); Z = np.array([search(PP, rng.permutation(sn), gs)[0] for _ in range(20)]); r = gain(PP, sn, *x)
        o.append(("asis", s, len(t), round(fx[0]), round(b), round(np.median(Z)), round(Z.max()), round(Z.std(), 1), *np.round(x, 0), round(r[1], 2), round(r[2], 2), round(b - climb(PP, sn, x, mode=1)[0])))
    P, T0 = eph.P.iloc[0], eph.T0.iloc[0]; sn = np.sin(2 * np.pi * (t - T0 - 2457000) / P); G = np.array([np.interp(LAM, LAM * (1 - 60 * q / C), np.where(np.isfinite(f), f, np.nanmedian(f))) for f, q in zip(F, sn)]); G[~np.isfinite(F)] = np.nan; PP = prepare(G, E, T); gs = (g0 - 20, g0, g0 + 20); b, x = search(PP, sn, gs); r = gain(PP, sn, *x); one = max(climb(PP, sn, (g, 60, 0), mode=1)[0] for g in gs)
    o.append(("moved", s, len(t), round(fx[0]), round(b), 0, 0, 0, *np.round(x, 0), round(r[1], 2), round(r[2], 2), round(b - one)))
    return o
if __name__ == "__main__":
    p = pd.read_pickle(ROOT + "/data/cat/parent.pkl"); I = [int(f[:-4]) for f in os.listdir(ROOT + "/data/spec")]; C_ = [int(x) for x in open(ROOT + "/data/cat/ids_ctl.txt").read().split()]
    lead = [1153521051977542528,1182815271557143168,4414990298821715968,4417300716349006848,4420733975766478080,6340886237443868032,1159783350517472896,1161181486927088640,4417451727399197696,4420512080576103936,4427154367758796672,4429108199921412992,672284534990520448,866471448236189696,866577344949617792,879801205655467136,3170209786034025472]
    c = p[p.source_id.isin([i for i in I if i in C_ + lead])]; R = []
    print("kind source visits fixed gain shuf_med shuf_max shuf_sd g KA KB a b second")
    with ProcessPoolExecutor(1) as ex:
        for o in ex.map(trial, [(s, col, j) for j, (s, col) in enumerate(zip(c.source_id, c.bp_rp))]):
            for r in o: print(*r, flush=True); R.append(r)
    pd.DataFrame(R).to_csv(ROOT + "/data/calib.csv", index=False)
