"""DataLink downloads in small groups; each CSV is reduced to data/<kind>/<id>.npz and deleted. usage: fetch.py KIND id,id,...|@file  (KIND spec|phot|mean)"""
from lib import *
import numpy as np, sys
T = {"spec": "EPOCH_SPECTRUM_RVS", "phot": "EPOCH_PHOTOMETRY", "mean": "MEAN_SPECTRUM_RVS"}
arr = lambda x: np.array([float(y) if y.strip() not in ("NaN", "null", "") else np.nan for y in str(x).strip('()[]"{}').split(",")], np.float32)
def get(kind, ids):
    u = "https://gea.esac.esa.int/data-server/data?ID=" + ",".join(map(str, ids)) + "&RELEASE=Gaia+DR4&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_GAIA&RETRIEVAL_TYPE=" + T[kind]; m = ""
    for a in range(10):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=420, context=CTX) as f: b = f.read()
            d = pd.read_csv(io.BytesIO(b)); assert "source_id" in d; return d
        except urllib.error.HTTPError as e: m = "HTTP %s %s" % (e.code, re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", e.read().decode(errors="replace")))[-200:])
        except Exception as e: m = repr(e)[:200]
        time.sleep(20 + 15 * a)
    raise QueryError(m)
def save(kind, d):
    done = []
    for s, g in d.groupby("source_id"):
        fn = f"{ROOT}/data/{kind}/{s}.npz"
        if kind == "phot": np.savez_compressed(fn, **{c: g[c].values for c in g.columns if c in ("g_obs_time", "g_mag", "g_flux_over_error", "g_flux", "g_flux_error", "bp_mag", "rp_mag", "transit_id", "variability_flag_g_reject", "photometry_flag_reject")})
        else:
            F = np.array([arr(x) for x in g.flux]); E = np.array([arr(x) for x in g.flux_error]); assert F.shape[1] == 961
            np.savez_compressed(fn, F=F, E=E, t=g.obs_time_rv.values if kind == "spec" else np.zeros(len(g)), cont=g.is_contaminated.astype(str).values, debl=g.deblended_ccds.values if "deblended_ccds" in g else 0)
        done.append(int(s))
    return done
if __name__ == "__main__":
    kind, a = sys.argv[1:3]; ids = [int(x) for x in (open(a[1:]).read().split() if a[0] == "@" else a.split(","))]; os.makedirs(f"{ROOT}/data/{kind}", exist_ok=True)
    ids = [i for i in ids if not os.path.exists(f"{ROOT}/data/{kind}/{i}.npz")]; n = 3 if kind == "spec" else (2 if kind == "mean" else 8)
    for i in range(0, len(ids), n):
        t = time.time(); q = ids[i:i+n]
        try: k = save(kind, get(kind, q)); print(kind, i + len(q), "/", len(ids), "got", len(k), "missing", sorted(set(q) - set(k)), "%.0fs" % (time.time() - t), flush=True)
        except Exception as e: print(kind, "ERROR", q, str(e)[:250], flush=True)
