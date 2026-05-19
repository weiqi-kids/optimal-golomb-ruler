"""Push to larger N to see trend."""
import random, math, time, json
from search import is_sidon, SidonState, lindstrom
from search2 import best_singer_in_N, best_erdos_turan_in_N, multistart_greedy_extend, sa_mild

random.seed(20260516)

def run(N, budget=120):
    t0 = time.time()
    print(f"\n=== N={N}  Lindstroem={lindstrom(N):.4f} ===", flush=True)
    sg = best_singer_in_N(N)
    print(f"  Singer raw:     size={len(sg)}, max={max(sg) if sg else 0}")
    et = best_erdos_turan_in_N(N)
    print(f"  ET raw:         size={len(et)}, max={max(et) if et else 0}")
    sg_ext = multistart_greedy_extend(N, sg, trials=10) if sg else []
    et_ext = multistart_greedy_extend(N, et, trials=10) if et else []
    print(f"  Singer extended:{len(sg_ext)}")
    print(f"  ET extended:    {len(et_ext)}")
    seed = max(sg_ext, et_ext, key=len)
    remain = budget - (time.time()-t0)
    if remain > 5:
        sa_out = sa_mild(N, seed, steps=200000)
        print(f"  SA mild:        {len(sa_out)}")
    else:
        sa_out = seed
    cands = [c for c in [sg_ext, et_ext, sa_out] if is_sidon(set(c))]
    best = max(cands, key=len)
    print(f"  ===> BEST: |S|={len(best)}, Lindstroem={lindstrom(N):.4f}, gap={lindstrom(N)-len(best):+.4f}")
    return {
        'N':N, 'lindstrom':lindstrom(N),
        'singer_size':len(sg_ext), 'et_size':len(et_ext), 'sa_size':len(sa_out),
        'best_size':len(best), 'gap':lindstrom(N)-len(best),
        'best_set': best,
        'time': time.time()-t0,
    }

if __name__ == '__main__':
    out = []
    for N in [20000, 50000, 100000]:
        out.append(run(N, budget=100))
    with open('/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/results3.json','w') as f:
        json.dump([{k:v for k,v in r.items() if k!='best_set'} for r in out], f, indent=2)
    with open('/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W143-work/best_sets3.json','w') as f:
        json.dump({str(r['N']):r['best_set'] for r in out}, f)
    print("\nSUMMARY:")
    print(f"{'N':>8} {'|S|':>6} {'Lindstroem':>14} {'gap':>9}")
    for r in out:
        print(f"{r['N']:>8} {r['best_size']:>6} {r['lindstrom']:>14.3f} {r['gap']:>+9.3f}")
