"""
W135 - Homometric Sidon census.

Enumerate Sidon k-sets with s_0 = 0, s_{k-1} = N (or diameter <= N_max),
group by difference multiset, count nontrivial (non-reflection) homometric classes.

Reflection: S = {0, s_1, ..., s_{k-2}, N} reflects to {0, N-s_{k-2}, ..., N-s_1, N}.

A homometric class is "nontrivial" if it contains a pair (S, S') with S != S' and S' != reflect(S).
"""
import sys
from itertools import combinations

def diffset(S):
    """Sorted tuple of pairwise differences (s_j - s_i for i<j)."""
    n = len(S)
    return tuple(sorted(S[j] - S[i] for i in range(n) for j in range(i+1, n)))

def reflect(S, N):
    """Reflection of Sidon set with diameter N."""
    return tuple(sorted(N - x for x in S))

def enumerate_sidon(k, N_max, start=0):
    """
    Enumerate all Sidon k-sets with s_0 = 0, s_{k-1} <= N_max.
    DFS with pairwise-difference pruning.
    Returns list of tuples.
    """
    results = []
    # state: current set S=[s_0,...,s_i], set of used differences D
    def dfs(S, D, last):
        if len(S) == k:
            results.append(tuple(S))
            return
        remaining = k - len(S)
        # need s_{i+1} > last; and s_{k-1} <= N_max
        # minimum increment: 1 (must be > last)
        for nxt in range(last+1, N_max+1):
            # new diffs: nxt - s for s in S
            new_diffs = [nxt - s for s in S]
            if len(set(new_diffs)) != len(new_diffs):
                continue
            if any(d in D for d in new_diffs):
                continue
            # feasibility: must fit remaining-1 more elements
            # minimum: need remaining-1 more values in (nxt, N_max]
            if N_max - nxt < remaining - 1:
                continue
            S.append(nxt)
            D2 = D | set(new_diffs)
            dfs(S, D2, nxt)
            S.pop()
    dfs([0], set(), 0)
    return results

def census(k, N_max, verbose=False):
    """
    Run census. Returns dict: difference_multiset -> list of sets.
    """
    sets = enumerate_sidon(k, N_max)
    classes = {}
    for S in sets:
        d = diffset(S)
        classes.setdefault(d, []).append(S)
    return sets, classes

def analyze(k, N_max, verbose=False):
    sets, classes = census(k, N_max)
    n_sets = len(sets)
    n_classes = len(classes)
    # For each class, determine if it's nontrivial: contains S, S' not related by reflection
    nontriv_classes = []
    for d, lst in classes.items():
        if len(lst) <= 1:
            continue
        # check: are all pairs reflections of each other?
        # specifically: is the class size > 2 ever, or are some pairs not reflection?
        # A class can have up to 2 elements if reflection is the only homometry (trivial).
        # A nontrivial class has |class| > 2 (since reflection orbits have size <= 2)
        # OR it has 2 elements that aren't reflections (would need different N).
        # Since all sets in a class share the diff multiset, they have the same max - min = N.
        # So they have the same diameter, and reflection is well-defined.
        if len(lst) > 2:
            nontriv_classes.append((d, lst))
            continue
        # |lst|==2: check if reflection pair
        S, T = lst
        N = max(S)  # diameter
        if reflect(S, N) != T:
            nontriv_classes.append((d, lst))
    if verbose:
        print(f"k={k}, N<={N_max}: {n_sets} Sidon sets, {n_classes} hom-classes, {len(nontriv_classes)} nontrivial")
        for d, lst in nontriv_classes[:5]:
            print(f"  class: {lst}")
    return n_sets, n_classes, len(nontriv_classes), nontriv_classes

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) >= 2:
        k = int(args[0]); N_max = int(args[1])
        analyze(k, N_max, verbose=True)
    else:
        # default: run census for k=4..10
        for k, N_max in [(4, 15), (5, 15), (6, 22), (7, 30), (8, 42), (9, 50), (10, 58)]:
            n_sets, n_classes, n_nontriv, nlist = analyze(k, N_max, verbose=False)
            print(f"k={k:2d}, N<={N_max:3d}: {n_sets:6d} Sidon sets, {n_classes:5d} hom-classes, {n_nontriv:3d} nontrivial")
            for d, lst in nlist[:3]:
                print(f"    class: {lst}")
