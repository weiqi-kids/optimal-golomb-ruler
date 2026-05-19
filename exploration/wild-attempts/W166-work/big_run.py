"""
W166: Run Sidon search at N = 10^5, 10^6, 10^7.

Optimizations:
- Use numpy bitmap for sums.
- Singer seed at appropriate q.
- Greedy augmentation with random ordering, multiple restarts.
- SA with adaptive k.
"""
import sys, time, math, random
import numpy as np
sys.path.insert(0, '.')
from singer_fast import singer_set_prime_fast
from big_search import SidonBitmap, lindstrom, greedy_random, sa_swap

def is_sidon(S):
    sums = set()
    n = len(S)
    Sl = sorted(S)
    for i in range(n):
        for j in range(i,n):
            s = Sl[i]+Sl[j]
            if s in sums: return False
            sums.add(s)
    return True

def run(N, q_singer=None, num_starts=5, sa_iter=500, time_limit=300):
    Lb = lindstrom(N)
    print(f"\n### N = {N:,}, Lindstrom = {Lb:.2f} ###")
    t_start = time.time()

    init = None
    if q_singer:
        t0 = time.time()
        S_s, M = singer_set_prime_fast(q_singer)
        # If M > N+1, restrict
        if M-1 > N:
            init = sorted([s for s in S_s if s <= N])
        else:
            init = sorted(S_s)
        print(f"  Singer q={q_singer}: M={M}, |init|={len(init)}, max={max(init)}, build_time={time.time()-t0:.1f}s")

    best = init if init else []
    print(f"  Starting multistart greedy ({num_starts} runs)...")
    for tr in range(num_starts):
        if time.time() - t_start > time_limit*0.5: break
        t0 = time.time()
        S = greedy_random(N, seed=tr, init=init)
        print(f"    Trial {tr}: |S|={len(S)}, time={time.time()-t0:.1f}s")
        if len(S) > len(best): best = S

    print(f"  After greedy: |S|={len(best)}, gap={Lb-len(best):.2f}")
    if len(best) > Lb:
        print(f"  *** EXCEEDS LINDSTROM ***")
        return best, Lb

    # SA
    if time.time() - t_start < time_limit:
        print(f"  Running SA ({sa_iter} iter)...")
        t0 = time.time()
        best = sa_swap(best, N, max_iter=sa_iter, seed=42)
        print(f"  After SA: |S|={len(best)}, time={time.time()-t0:.1f}s, gap={Lb-len(best):.2f}")

    if len(best) > Lb:
        print(f"  *** EXCEEDS LINDSTROM ***")
    else:
        print(f"  Final: |S|={len(best)}, gap={Lb-len(best):.2f} (within bound)")
    return best, Lb

if __name__ == "__main__":
    # N = 10^4: should give ~110 elements (Lindstrom)
    run(10000, q_singer=97, num_starts=3, sa_iter=300, time_limit=60)

    # N = 10^5: Lindstrom ~ 325
    run(100000, q_singer=199, num_starts=2, sa_iter=100, time_limit=180)

    # N = 5*10^5: explore region just below 10^6
    # run(500000, q_singer=199, num_starts=1, sa_iter=20, time_limit=240)
