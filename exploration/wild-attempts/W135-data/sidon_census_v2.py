"""
W135 - extended census with faster pruning.
"""
import sys
import time
from itertools import combinations

def reflect(S, N):
    return tuple(sorted(N - x for x in S))

def diffset(S):
    n = len(S)
    return tuple(sorted(S[j] - S[i] for i in range(n) for j in range(i+1, n)))

def enumerate_sidon_diam(k, N_min, N_max):
    """
    Enumerate Sidon k-sets with s_0=0, diameter s_{k-1} in [N_min, N_max].
    """
    results = []
    def dfs(S, D, last, remaining):
        if remaining == 0:
            if N_min <= S[-1] <= N_max:
                results.append(tuple(S))
            return
        # last element must be in [N_min, N_max]; ensure we can still reach
        # If remaining==1, next element is final: nxt in [last+1, N_max], also >= N_min
        for nxt in range(last+1, N_max+1):
            # new diffs: nxt - s for s in S
            new_diffs = [nxt - s for s in S]
            if any(d in D for d in new_diffs):
                continue
            # also check uniqueness among new_diffs themselves
            ns = set(new_diffs)
            if len(ns) != len(new_diffs):
                continue
            # need remaining-1 more elements in (nxt, N_max]
            if N_max - nxt < remaining - 1:
                continue
            # if remaining==1, nxt is final; check N_min
            if remaining == 1 and nxt < N_min:
                continue
            S.append(nxt)
            D2 = D | ns
            dfs(S, D2, nxt, remaining - 1)
            S.pop()
    dfs([0], set(), 0, k - 1)
    return results

def analyze(k, N_min, N_max):
    t0 = time.time()
    sets = enumerate_sidon_diam(k, N_min, N_max)
    classes = {}
    for S in sets:
        d = diffset(S)
        classes.setdefault(d, []).append(S)
    nontriv = []
    for d, lst in classes.items():
        if len(lst) <= 1:
            continue
        if len(lst) > 2:
            nontriv.append((d, lst))
            continue
        S, T = lst
        N = max(S)
        if reflect(S, N) != T:
            nontriv.append((d, lst))
    elapsed = time.time() - t0
    print(f"k={k:2d}, N in [{N_min},{N_max}]: {len(sets):8d} Sidon sets, {len(classes):7d} classes, {len(nontriv):4d} nontrivial  [{elapsed:.1f}s]")
    return sets, classes, nontriv

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3:
        k = int(args[0]); N_min = int(args[1]); N_max = int(args[2])
        sets, classes, nontriv = analyze(k, N_min, N_max)
        for d, lst in nontriv[:5]:
            print(f"  class: {lst}")
    else:
        # extended census
        # increase ranges from W132's baseline
        runs = [
            (7, 0, 35),
            (7, 0, 40),
            (8, 0, 45),
            (8, 0, 50),
            (9, 0, 55),
            (10, 0, 62),
            (11, 0, 75),
        ]
        for k, N_min, N_max in runs:
            sets, classes, nontriv = analyze(k, N_min, N_max)
            for d, lst in nontriv[:2]:
                print(f"    nontrivial: {lst}")
