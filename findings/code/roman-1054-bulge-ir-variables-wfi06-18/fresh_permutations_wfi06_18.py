"""WFI06-18 version of scripts/fresh_permutations.py. The per-detector cuts for WFI07-18 were not logged, so each cut is first
re-derived exactly as roman_agent/group_control.py does (rng seed 7, 20 group permutations, largest grid cut with mean <= 1)
and checked against the pass list in data/group_control_*; then 100 fresh permutations (seed 1000+det) give the
false-positive expectation at that cut. Usage: python scripts/fresh_permutations_wfi06_18.py > data/fresh_permutations_1054_wfi06-18.txt"""
import numpy as np, pandas as pd
def eta(m): return np.mean(np.diff(m)**2)/np.var(m)
tot=0; totreal=0
for d in range(6,19):
    det=f'{d:02d}'
    lc=pd.read_parquet(f'data/lightcurves_1054_wfi{det}_sat.parquet',columns=['exposure','start','star','mag_cal'])
    st=pd.read_parquet(f'data/varstats_1054_wfi{det}_sat.parquet')
    g=pd.read_parquet(f'data/group_control_1054_wfi{det}_sat.parquet')
    exps=lc.groupby('exposure').start.min().sort_values(); grp=(exps.diff().dt.total_seconds().fillna(0)>600).cumsum()
    big=((st.scatter_excess>2)|(st.p2p_excess>2)).to_numpy()
    piv=lc.pivot_table(index='exposure',columns='star',values='mag_cal').reindex(exps.index)[st.star]
    groups=[np.where(grp.to_numpy()==k)[0] for k in sorted(grp.unique())]
    A=piv.to_numpy(); real=np.array([eta(c[~np.isnan(c)]) for c in A.T])
    rng7=np.random.default_rng(7); perms=[]
    for _ in range(20):
        o=np.concatenate([groups[i] for i in rng7.permutation(len(groups))]); perms.append(np.array([eta(c[~np.isnan(c)]) for c in A[o].T]))
    perms=np.array(perms); cuts=np.linspace(0.2,0.84,129)
    cut=max(c for c in cuts if ((perms<c)&big).sum(1).mean()<=1.0)
    same=set(st.star[(real<cut)&big])==set(g.star[g.pass_group_cut])
    rng=np.random.default_rng(1000+d); fps=[]
    for _ in range(100):
        o=np.concatenate([groups[i] for i in rng.permutation(len(groups))])
        e=np.array([eta(c[~np.isnan(c)]) for c in A[o].T]); fps.append(((e<cut)&big).sum())
    fps=np.array(fps); nreal=int(((real<cut)&big).sum()); tot+=fps.mean(); totreal+=nreal
    print(f"WFI{det}: groups {[len(x) for x in groups]} exps {len(exps)} stars {len(st)} big {big.sum()} cut {cut:.3f} (reproduces file pass list: {same}) real {nreal} (file pass {int(g.pass_group_cut.sum())})  fresh-100-perm FP mean {fps.mean():.2f} sd {fps.std():.2f} max {fps.max()}  P(FP>=3) {(fps>=3).mean():.2f}",flush=True)
print(f'total: {totreal} real vs {tot:.2f} expected FP over WFI06-18')
