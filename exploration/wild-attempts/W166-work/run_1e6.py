"""
W166: Pure greedy / random search at N = 10^6.
Test: can we exceed Lindstrom (1031)?

Implementation notes:
- N+1 = 10^6+1, bitmap for sums is 2N+1 = 2*10^6+1 booleans (2MB).
- For each candidate c, we check |S| sums. With |S| ~ 1000, this is 1000 lookups per candidate.
- 10^6 candidates * 1000 checks = 10^9 ops. Too slow in pure Python (~1000s).

Acceleration: use numpy for batch checks!
For each candidate c, we want to know: is any of {c + s : s in S} in sums-bitmap?
We can precompute S as numpy array, then test sums[c+S] in vectorized fashion.
"""
import sys, time, math, random
import numpy as np
sys.path.insert(0, '.')
from singer_fast import singer_set_prime_fast

def lindstrom(N): return math.sqrt(N)+N**0.25+1

def sidon_greedy_numpy(N, init=None, seed=0, time_limit=120):
    """Greedy Sidon construction with numpy acceleration."""
    rng = np.random.default_rng(seed)
    sums = np.zeros(2*N+1, dtype=bool)
    in_S = np.zeros(N+1, dtype=bool)
    S = []

    if init:
        # Verify and add init
        for c in sorted(init):
            S.append(c)
        S_arr = np.array(S, dtype=np.int64)
        # Build sumset
        for i in range(len(S)):
            for j in range(i, len(S)):
                sums[S[i]+S[j]] = True
        in_S[S_arr] = True

    # Candidate order
    candidates = np.arange(N+1)
    rng.shuffle(candidates)

    S_arr = np.array(S, dtype=np.int64) if S else np.array([], dtype=np.int64)
    t0 = time.time()
    added = 0
    for c in candidates:
        if time.time() - t0 > time_limit: break
        if in_S[c]: continue
        c = int(c)
        if sums[2*c]: continue
        if len(S_arr) > 0:
            ns = S_arr + c  # vector of candidate new sums
            # Check no collision with existing
            if np.any(sums[ns]):
                continue
        # Accept c
        if len(S_arr) > 0:
            sums[ns] = True
        sums[2*c] = True
        in_S[c] = True
        S.append(c)
        S_arr = np.append(S_arr, c) if len(S_arr) > 0 else np.array([c], dtype=np.int64)
        added += 1
        if added % 100 == 0:
            print(f"    |S|={len(S)}, time={time.time()-t0:.1f}s")
    return sorted(S)


def run(N, q_singer=None, num_trials=1, time_per_trial=120):
    Lb = lindstrom(N)
    print(f"\n### N = {N:,}, Lindstrom = {Lb:.2f} ###")
    init = None
    if q_singer:
        t0 = time.time()
        S_s, M = singer_set_prime_fast(q_singer)
        if M-1 > N:
            init = sorted([s for s in S_s if s <= N])
        else:
            init = sorted(S_s)
        print(f"  Singer q={q_singer}: M={M}, |init|={len(init)}, max={max(init)}, build={time.time()-t0:.1f}s")

    best = init[:] if init else []
    for tr in range(num_trials):
        t0 = time.time()
        S = sidon_greedy_numpy(N, init=init, seed=tr, time_limit=time_per_trial)
        print(f"  Trial {tr}: |S|={len(S)}, time={time.time()-t0:.1f}s, gap={Lb-len(S):.2f}")
        if len(S) > len(best): best = S
    print(f"  BEST: |S|={len(best)}, Lindstrom={Lb:.2f}, gap={Lb-len(best):.2f}, " +
          ('*** EXCEEDS ***' if len(best) > Lb else 'within bound'))
    return best, Lb

if __name__ == "__main__":
    # Quick N=10^4 sanity
    run(10000, q_singer=97, num_trials=1, time_per_trial=10)
    # N = 10^5
    run(100000, q_singer=199, num_trials=1, time_per_trial=30)
    # N = 10^6 - the main target
    run(1000000, q_singer=199, num_trials=1, time_per_trial=180)
