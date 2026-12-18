"""Run roman_agent.pixcheck over several detectors with a network timeout and retries (added 2026-12-14: a plain run hung
for 30 min on three stalled downloads, because urllib has no default timeout). Patches data.fetch only inside this process:
60 s socket timeout, up to 6 attempts per file, partial files deleted between attempts. Skips detectors that already have
data/pixcheck_1054_wfiNN.csv; a detector that still fails is reported and the run moves on.
Usage: python scripts/pixcheck_run.py 07 08 ..."""
import socket, sys, time, traceback, urllib.request
sys.path.insert(0, ".")
from roman_agent import data, pixcheck
socket.setdefaulttimeout(60)
def fetch(key, keep=True):
    dest = data.CACHE / key.replace("/", "__")
    if dest.exists(): return dest
    tmp = dest.with_suffix(dest.suffix + ".part")
    for a in range(6):
        try:
            urllib.request.urlretrieve(data.HTTP + key, tmp); tmp.rename(dest); return dest
        except Exception as e:
            tmp.unlink(missing_ok=True); print(f"  retry {a + 1} {key.split('/')[-1]}: {e!r}"[:160], flush=True); time.sleep(10)
    raise RuntimeError(f"download failed: {key}")
data.fetch = fetch; pixcheck.data.fetch = fetch
for det in sys.argv[1:]:
    if (data.ROOT / "data" / f"pixcheck_1054_wfi{det}.csv").exists(): print(f"WFI{det}: exists, skipped", flush=True); continue
    try: pixcheck.run("1054", det)
    except Exception: print(f"FAIL WFI{det}:", traceback.format_exc()[-300:], flush=True)
    finally:
        for p in data.CACHE.glob("*cal.asdf*"):
            if f"_wfi{det}_" in p.name: p.unlink(missing_ok=True)
print("done", flush=True)
