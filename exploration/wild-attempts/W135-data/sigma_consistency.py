"""
W135 - Combinatorial-algebraic analysis of homometric Sidon companions.

GIVEN: A Sidon k-set S with diameter N and distinct differences d_1 < d_2 < ... < d_m, m = C(k,2).
A homometric companion T is a Sidon k-set with EXACTLY the same differences (as a set, since they're distinct).

This is equivalent to: a bijection σ: edges_T → edges_S (where edges = ordered pairs i<j)
such that for each edge (i, j) of T, t_j - t_i = d_{σ(i,j)}.

T must satisfy:
- t_0 = 0 (after translation normalization)
- t_{k-1} = N (after we identify the max-difference edge as (0, k-1) in T as well)
- Each pair difference matches some d_β.

KEY ALGEBRAIC FACT: Fix S, fix σ. The equations
  t_j - t_i = d_{σ(i,j)} for each (i,j), 0 ≤ i < j ≤ k-1
overdetermine t. There are C(k,2) equations in k - 2 free unknowns (since t_0 = 0, t_{k-1} = N).

For T to exist: the equations must be CONSISTENT (form a valid edge-labeling of K_k giving a metric).

Consistency necessary conditions:
1. Triangle: d_σ(i,j) + d_σ(j,l) = d_σ(i,l) for all i < j < l (since t_j - t_i + t_l - t_j = t_l - t_i).
2. Diameter: σ((0, k-1)) corresponds to the largest difference d_m = N.

This is essentially: a TRIANGULATION of the differences into a tree (spanning tree on K_k determining all values) plus consistency on non-tree edges.

ENUMERATE: For each Sidon set S with diameter N, find all T sharing the difference set:
- Pick t_0 = 0.
- For each candidate t_1, the difference d = t_1 - 0 must be in d_set.
- Continue greedily.
"""

from itertools import permutations

def diff_set(S):
    """Return sorted tuple of pairwise differences."""
    n = len(S)
    return sorted(S[j] - S[i] for i in range(n) for j in range(i+1, n))

def find_companions(diffs, k, N):
    """
    Find all Sidon k-sets T = (0 = t_0, t_1, ..., t_{k-1} = N) such that
    pairwise differences = diffs (as multiset).
    """
    diffs_set = set(diffs)
    diffs_multi = sorted(diffs)
    m = len(diffs)
    results = []
    def backtrack(T, used_diffs):
        if len(T) == k:
            if T[-1] == N:
                results.append(tuple(T))
            return
        # next element t > last(T)
        # all diffs from new element to existing T elements must be in remaining diffs
        last = T[-1]
        for nxt in range(last+1, N+1):
            new_diffs = [nxt - t for t in T]
            ok = True
            cnt = {}
            for d in new_diffs:
                if d not in diffs_set:
                    ok = False
                    break
                cnt[d] = cnt.get(d, 0) + 1
            if not ok:
                continue
            # Check all new_diffs are available in remaining
            remaining = used_diffs.copy()
            for d in new_diffs:
                if remaining.get(d, 0) <= 0:
                    ok = False
                    break
                remaining[d] -= 1
            if not ok:
                continue
            # also ensure: if remaining elements needed = k - len(T) - 1 > 0, must have remaining diffs
            T.append(nxt)
            backtrack(T, remaining)
            T.pop()
    # initial: t_0 = 0
    init_used = {}
    for d in diffs:
        init_used[d] = init_used.get(d, 0) + 1
    backtrack([0], init_used)
    return results

def reflect(S, N):
    return tuple(sorted(N - x for x in S))

if __name__ == "__main__":
    # Test on Bloom hexad
    B = (0, 1, 4, 10, 12, 17)
    diffs_B = diff_set(B)
    print(f"Bloom B={B}, diffs={diffs_B}")
    print(f"Number of distinct diffs: {len(set(diffs_B))}")
    companions = find_companions(diffs_B, 6, 17)
    print(f"Companions: {companions}")
    print(f"Number: {len(companions)}")
    # Check reflection
    for c in companions:
        print(f"  {c}, reflection of B? {reflect(B, 17) == c}, reflection of self? {reflect(c, 17) == c}")
