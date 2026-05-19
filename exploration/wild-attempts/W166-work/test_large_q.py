"""
W166: Test Singer construction at large prime q, then augment to reach larger N.
Goal: at N = 10^6, Lindstrom gives ~1031. Singer at q=1009 (prime) gives M=1019099, |S|=1010.
We need to add ~22 more elements to exceed Lindstrom.

This test will:
1. Build Singer for various q.
2. Lift to [0, M-1] and verify Sidon.
3. Attempt to augment in [0, M-1] - we expect gain 0 (Singer is perfect difference set).
4. Try expanding window to [0, 2M] etc. and augment from a smaller-q Singer.
"""
import sys, time, math
sys.path.insert(0, '.')
from singer import singer_set_prime
from sidon_search import is_sidon, sidon_sumset, lindstrom_bound, greedy_augment

import sympy

def find_prime_near(target):
    """Find smallest prime >= target."""
    n = target
    while not sympy.isprime(n):
        n += 1
    return n

def expand_singer_to_N(q, N_target, trials=3, verbose=True):
    """
    Take Singer set in [0, M-1], M=q^2+q+1.
    If M >= N_target, restrict Singer to [0, N_target] (always Sidon).
    If M < N_target, augment with extra elements in [M, N_target].
    """
    S_mod, M = singer_set_prime(q)
    Lb = lindstrom_bound(N_target)

    if M >= N_target + 1:
        # Restrict
        S = [s for s in S_mod if s <= N_target]
        assert is_sidon(S)
        if verbose:
            print(f"  q={q}, M={M} >= N+1, restricted |S|={len(S)}, Lindstrom({N_target})={Lb:.2f}, gap={Lb-len(S):.2f}")
        return S, N_target, Lb

    # M < N_target. Singer fills [0, M-1] with |S| = q+1.
    # We need to add elements c in [M, N_target] such that augmented set still Sidon.
    S0 = sorted(S_mod)
    if verbose:
        print(f"  q={q}, M={M} < N_target={N_target}, augmenting up to N_target")
        print(f"  Singer base: |S0|={len(S0)}, sqrt(N_target)={math.sqrt(N_target):.2f}, Lindstrom={Lb:.2f}")

    best_S = list(S0)
    for trial in range(trials):
        import random
        random.seed(trial)
        S = list(S0)
        sums = sidon_sumset(S)
        candidates = list(range(M, N_target+1))
        random.shuffle(candidates)
        t0 = time.time()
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
        if verbose:
            print(f"    Trial {trial}: |S|={len(S)}, time={time.time()-t0:.1f}s, gap={Lb-len(S):.2f}")
        if len(S) > len(best_S):
            best_S = sorted(S)
            if len(best_S) > Lb:
                print(f"  *** EXCEEDS LINDSTROM at N={N_target}: |S|={len(best_S)} > {Lb:.2f} ***")
                return best_S, N_target, Lb
    return sorted(best_S), N_target, Lb

if __name__ == "__main__":
    # Test at N = 10^4 first
    print("=== N = 10^4 ===")
    for q in [89, 97]:
        S, N, Lb = expand_singer_to_N(q, 10000, trials=2)

    # N = 10^5
    print("\n=== N = 10^5 ===")
    for q in [307, 311, 313, 317]:
        S, N, Lb = expand_singer_to_N(q, 100000, trials=2)
