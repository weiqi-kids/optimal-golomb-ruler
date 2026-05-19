"""
W166: Run actual Sidon search experiment.

For each prime q in test list:
  1. Build Singer set in [0, M-1], M=q^2+q+1.
  2. Verify Sidon.
  3. Report |S|=q+1 vs Lindstrom(M-1)=sqrt(M-1)+(M-1)^{1/4}+1.
  4. Attempt augmentation in [0, M-1]: should fail (Singer is tight in Z/M).
  5. Try to "extend window" upward: lift Singer to [0, M+L] for various L,
     check if more elements can be added beyond M. Note: lifting Singer beyond
     [0, M-1] is NOT automatically Sidon because differences may collide modulo M
     but be distinct as integers. So we use integer Sidon check.

Output: table of (q, M, |S|, Lindstrom, gap, augment_gain).
"""
import sys, time, math, random
sys.path.insert(0, '.')
from singer_fast import singer_set_prime_fast

def is_sidon_strict(S):
    """Check Sidon as integers: all a+b for a<=b in S distinct."""
    n = len(S)
    Sl = sorted(S)
    sums = set()
    for i in range(n):
        for j in range(i, n):
            s = Sl[i]+Sl[j]
            if s in sums:
                return False
            sums.add(s)
    return True

def sumset(S):
    Sl = sorted(S)
    n = len(Sl)
    sums = set()
    for i in range(n):
        for j in range(i, n):
            sums.add(Sl[i]+Sl[j])
    return sums

def lindstrom(N):
    return math.sqrt(N) + N**0.25 + 1

def augment_in_window(S0, N_max, candidates=None, verbose=False):
    """Given Sidon set S0 in [0, N_max], greedily add candidates from [0, N_max]
    preserving Sidon property. If candidates is None, use full range minus S0.
    Returns augmented sorted list."""
    S = sorted(S0)
    sums = sumset(S)
    Sset = set(S)
    if candidates is None:
        candidates = [c for c in range(N_max+1) if c not in Sset]
    else:
        candidates = [c for c in candidates if c not in Sset]
    random.shuffle(candidates)
    for c in candidates:
        if 2*c in sums: continue
        new_sums = set()
        ok = True
        for x in S:
            ns = c + x
            if ns in sums or ns in new_sums:
                ok = False; break
            new_sums.add(ns)
        if ok:
            S.append(c)
            sums.add(2*c)
            sums.update(new_sums)
    return sorted(S)

def experiment_singer(q, runs=10, augment_window=None, verbose=True):
    """Run Singer experiment at prime q with given augmentation window size.
    augment_window: if None, use N=M-1. Otherwise N = augment_window."""
    t0 = time.time()
    S_mod, M = singer_set_prime_fast(q)
    if verbose:
        print(f"[q={q}, M={M}] Singer built in {time.time()-t0:.1f}s, |S|={len(S_mod)}")

    N = augment_window if augment_window is not None else M-1
    assert max(S_mod) <= N, "Singer max exceeds N"
    Lb = lindstrom(N)
    if verbose:
        print(f"  N={N}, sqrt(N)={math.sqrt(N):.2f}, Lindstrom={Lb:.2f}, Singer|S|={len(S_mod)}, gap={Lb-len(S_mod):.2f}")

    best_size = len(S_mod)
    best_S = sorted(S_mod)
    for r in range(runs):
        random.seed(r)
        S_aug = augment_in_window(S_mod, N)
        if len(S_aug) > best_size:
            best_size = len(S_aug)
            best_S = S_aug
        if verbose and (r < 3 or r == runs-1):
            print(f"  Run {r}: |S|={len(S_aug)}, gap={Lb-len(S_aug):.2f}")
    if verbose:
        print(f"  BEST: |S|={best_size}, gap={Lb-best_size:.2f}, {'*** EXCEEDS LINDSTROM ***' if best_size > Lb else ''}")
    return best_S, N, Lb, M

if __name__ == "__main__":
    # Phase 1: Singer at q, N=M-1
    print("=== Phase 1: Singer at q with N = M-1 ===")
    for q in [31, 53, 97, 199]:
        experiment_singer(q, runs=5)
        print()

    # Phase 2: Singer at q, augmentation in window beyond M
    print("\n=== Phase 2: Singer at smaller q, larger N (augmentation room) ===")
    # q=53 (M=2863): try N=10000, N=20000
    for q in [53]:
        for N_target in [5000, 10000, 50000]:
            print(f"\n-- q={q}, N_target={N_target}")
            experiment_singer(q, runs=3, augment_window=N_target)
