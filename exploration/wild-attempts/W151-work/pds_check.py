"""
W151 — Check PDS-saturation for G(S).

W149 noted there are 5 inequivalent PDS at (31, 6, 1). Compute G(S) for each.
If all have same G, then G is PDS-saturated.

Method: enumerate all Sidon subsets of Z_31 of size 6 (these are exactly the
(31,6,1)-PDS up to translation). Group them into multiplier-equivalence classes:
two sets are equivalent under multipliers if one is obtained from the other by
multiplication a*S + b for a in (Z/N)^*.

Count equivalence classes and compute G(S) for each.
"""

import math
from collections import Counter

def multiplier_group_cyclic(N, S):
    S_set = set(s % N for s in S)
    mults = []
    for a in range(1, N):
        if math.gcd(a, N) != 1:
            continue
        aS = set((a * s) % N for s in S)
        x0 = min(aS)
        for s0 in S_set:
            b = (s0 - x0) % N
            shifted = set((y + b) % N for y in aS)
            if shifted == S_set:
                mults.append((a, b))
                break
    return mults

def all_sidon_translation_normalized(N, k):
    """Sidon subsets of Z_N of size k, with 0 fixed (translation-normalized)."""
    results = []
    def backtrack(S, last, diffs):
        if len(S) == k:
            results.append(tuple(S))
            return
        for x in range(last + 1, N):
            ok = True
            new_diffs = []
            for y in S:
                d1 = (x - y) % N
                d2 = (y - x) % N
                if d1 in diffs or d2 in diffs:
                    ok = False; break
                if d1 in new_diffs or d2 in new_diffs:
                    ok = False; break
                new_diffs.extend([d1, d2])
            if ok:
                S.append(x)
                diffs.update(new_diffs)
                backtrack(S, x, diffs)
                S.pop()
                for d in new_diffs:
                    diffs.discard(d)
    backtrack([0], -1, set())
    return results

def equivalence_classes_under_multipliers(N, sidon_sets):
    """Group Sidon sets by multiplier equivalence: S ~ S' iff there exist
    (a, b) with a in (Z/N)^* and a*S + b = S' as sets.
    """
    sidon_sets = [tuple(sorted(s)) for s in sidon_sets]
    sidon_idx = {s: i for i, s in enumerate(sidon_sets)}
    n = len(sidon_sets)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        px, py = find(x), find(y)
        if px != py:
            parent[px] = py
    for i, S in enumerate(sidon_sets):
        S_set = set(S)
        for a in range(1, N):
            if math.gcd(a, N) != 1:
                continue
            aS = set((a*s) % N for s in S_set)
            # All translates of aS
            for b in range(N):
                shifted = tuple(sorted(((y + b) % N) for y in aS))
                # Normalize to start with 0
                m = shifted[0]
                normed = tuple(sorted((x - m) % N for x in shifted))
                if normed in sidon_idx:
                    union(i, sidon_idx[normed])
    classes = {}
    for i in range(n):
        r = find(i)
        classes.setdefault(r, []).append(sidon_sets[i])
    return list(classes.values())

# ===========================================
print("="*72)
print("(31, 6, 1): multiplier equivalence classes")
print("="*72)
N, k = 31, 6
sidons = all_sidon_translation_normalized(N, k)
print(f"Found {len(sidons)} translation-normalized Sidon sets of size {k} in Z_{N}")

classes = equivalence_classes_under_multipliers(N, sidons)
print(f"Number of multiplier-equivalence classes: {len(classes)}")
for i, cls in enumerate(classes):
    rep = cls[0]
    mults = multiplier_group_cyclic(N, list(rep))
    print(f"  Class {i}: size {len(cls)}, G(rep)={len(mults)}, rep={rep}")

# ===========================================
print("\n" + "="*72)
print("(57, 8, 1) — Singer q=7 PDS")
print("="*72)
N, k = 57, 8
sidons = all_sidon_translation_normalized(N, k)
print(f"Found {len(sidons)} translation-normalized Sidon sets of size {k} in Z_{N}")

classes = equivalence_classes_under_multipliers(N, sidons)
print(f"Number of multiplier-equivalence classes: {len(classes)}")
for i, cls in enumerate(classes):
    rep = cls[0]
    mults = multiplier_group_cyclic(N, list(rep))
    print(f"  Class {i}: size {len(cls)}, G(rep)={len(mults)}, rep={rep}")

# ===========================================
print("\n" + "="*72)
print("(21, 5, 1) — Singer q=4 PDS (q is prime power 4)")
print("="*72)
N, k = 21, 5
sidons = all_sidon_translation_normalized(N, k)
print(f"Found {len(sidons)} translation-normalized Sidon sets of size {k} in Z_{N}")
classes = equivalence_classes_under_multipliers(N, sidons)
print(f"Number of multiplier-equivalence classes: {len(classes)}")
for i, cls in enumerate(classes):
    rep = cls[0]
    mults = multiplier_group_cyclic(N, list(rep))
    print(f"  Class {i}: size {len(cls)}, G(rep)={len(mults)}, rep={rep}")
