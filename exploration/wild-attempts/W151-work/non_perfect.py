"""
Investigate G(S) for non-perfect Sidon sets:

(a) Sidon sets of size LESS than q+1 in Z_{q^2+q+1}
(b) Sidon sets in Z (integer Sidon, not cyclic)
(c) Sidon sets in Z_M for various M (not of the form q^2+q+1)
"""

from full_experiment import (multiplier_group_cyclic, multiplier_group_no_shift,
                              all_sidon_subsets_size_k_in_ZN, random_sidon_in_ZN,
                              graph_aut_oriented, graph_aut_reflection)
from singer_robust import construct_singer
from collections import Counter
import math

def integer_multiplier_group(S):
    """For integer Sidon S, multipliers a in Z\{0} with a*S = S + b for some b.
    Only possibilities: a = +1 (b=0), a = -1 (b = max+min if S is symmetric).
    Returns 1 or 2.
    """
    s_min = S[0]
    s_max = S[-1]
    S_set = set(S)
    g = 1
    target = s_min + s_max
    if set(target - s for s in S) == S_set:
        g += 1
    return g

# ----------------------------------------------------------------------
print("=" * 72)
print("(a) Sidon sets of size k < q+1 in Z_{q^2+q+1}")
print("=" * 72)

for q in [3, 5, 7, 11]:
    N = q*q + q + 1
    print(f"\n--- N={N} (q={q}, perfect size={q+1}) ---")
    for k in range(2, q+2):
        try:
            all_S = all_sidon_subsets_size_k_in_ZN(N, k, max_count=2000)
        except Exception as e:
            print(f"  k={k}: error {e}")
            continue
        g_values = []
        for S in all_S:
            mults = multiplier_group_cyclic(N, list(S))
            g_values.append(len(mults))
        if not g_values:
            print(f"  k={k}: no Sidon found")
            continue
        c = Counter(g_values)
        print(f"  k={k}: {len(all_S)} sets, G distribution: {dict(c)}")

# ----------------------------------------------------------------------
print("\n" + "=" * 72)
print("(b) Sidon sets in Z (integer): G via affine automorphisms")
print("=" * 72)

# Generate Sidon sets of size 4..8 in [0, max] and check for reflection symmetry
def all_integer_sidon_in_range(max_val, k, max_count=10**4):
    """All integer Sidon sets of size k in [0, max_val] with 0 fixed."""
    results = []
    def backtrack(S, last, diffs):
        if len(S) == k:
            results.append(tuple(S))
            return True
        for x in range(last + 1, max_val + 1):
            ok = True
            new_diffs = []
            for y in S:
                d = x - y
                if d in diffs:
                    ok = False; break
                new_diffs.append(d)
            if ok:
                S.append(x)
                diffs.update(new_diffs)
                if len(results) >= max_count:
                    return False
                if not backtrack(S, x, diffs):
                    return False
                S.pop()
                for d in new_diffs:
                    diffs.discard(d)
        return True
    backtrack([0], -1, set())
    return results

print("\n--- Integer Sidon sets in [0, 30], by size k ---")
for k in range(2, 7):
    all_S = all_integer_sidon_in_range(30, k, max_count=10000)
    g_values = [integer_multiplier_group(list(S)) for S in all_S]
    c = Counter(g_values)
    n = len(all_S)
    n_sym = c.get(2, 0)
    pct_sym = (n_sym / n * 100) if n > 0 else 0
    print(f"  k={k}: {n} sets, G dist: {dict(c)}, symmetric: {n_sym} ({pct_sym:.1f}%)")

# ----------------------------------------------------------------------
print("\n" + "=" * 72)
print("(c) Sidon sets in Z_M for M not of perfect-difference-set form")
print("=" * 72)

# Skipping perfect-difference sizes, try larger N at same k
for (N, k) in [(11, 4), (15, 4), (17, 4), (19, 4), (23, 4), (29, 4),
               (37, 5), (41, 5), (43, 5), (47, 5),
               (50, 6), (60, 6), (70, 6), (100, 8), (150, 10)]:
    try:
        all_S = all_sidon_subsets_size_k_in_ZN(N, k, max_count=5000)
    except Exception as e:
        print(f"  N={N}, k={k}: error {e}")
        continue
    g_values = [len(multiplier_group_cyclic(N, list(S))) for S in all_S]
    c = Counter(g_values)
    print(f"  N={N}, k={k}: {len(all_S)} sets, G dist: {dict(c)}")
    # Show high-G example
    if g_values:
        max_g = max(g_values)
        high_g = [S for S, g in zip(all_S, g_values) if g == max_g]
        print(f"    max G = {max_g}, achieved by {len(high_g)} sets, example: {list(high_g[0])}")
