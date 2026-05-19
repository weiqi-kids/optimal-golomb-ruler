"""
Verify isomorphism class count for cyclic difference sets at (31, 6, 1)
and (57, 8, 1).

Two cyclic DS are equivalent iff related by multiplier + translation.
Two cyclic DS are isomorphic as 2-designs iff related by ANY permutation
of Z_N that preserves incidence — but for cyclic DS this is well-known to
correspond to "automorphisms of the underlying combinatorial design".

The W149 claim of 5 non-iso PDS at (31, 6, 1) likely refers to:
  - The number of non-equivalent (a*S + b)-classes, which the literature
    sometimes counts including non-coprime a, OR
  - The number of non-isomorphic SBIBDs from these difference sets.

Let me check this against multiplier theorem.
"""

import math
from collections import Counter

def all_sidon_translation_normalized(N, k):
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

def normalize_to_minimal(S, N):
    """Translate S to start at 0."""
    m = min(S)
    return tuple(sorted((x - m) % N for x in S))

def multiplier_orbit(N, S):
    """Set of all sets equivalent to S under a*S + b for a coprime to N."""
    orbit = set()
    S_set = set(S)
    for a in range(1, N):
        if math.gcd(a, N) != 1:
            continue
        aS = set((a*s) % N for s in S_set)
        for b in range(N):
            shifted = tuple(sorted((y + b) % N for y in aS))
            normed = normalize_to_minimal(shifted, N)
            orbit.add(normed)
    return orbit

def isomorphism_orbit_full(N, S):
    """All cyclic-equivalent sets including non-coprime multipliers."""
    orbit = set()
    S_set = set(S)
    for a in range(N):
        aS = set((a*s) % N for s in S_set)
        if len(aS) != len(S_set):
            continue
        for b in range(N):
            shifted = tuple(sorted((y + b) % N for y in aS))
            normed = normalize_to_minimal(shifted, N)
            orbit.add(normed)
    return orbit

def num_orbits(N, k, fn):
    """Count orbits under given equivalence."""
    sidons = all_sidon_translation_normalized(N, k)
    sidons = [tuple(sorted(s)) for s in sidons]
    print(f"N={N}, k={k}: {len(sidons)} translation-normalized Sidon sets")
    sidon_set = set(sidons)
    seen = set()
    classes = []
    for s in sidons:
        if s in seen: continue
        orb = fn(N, list(s)) & sidon_set
        seen.update(orb)
        classes.append(orb)
    return classes

print("="*72)
print("(31, 6, 1): coprime-multiplier orbits")
print("="*72)
N, k = 31, 6
classes = num_orbits(N, k, multiplier_orbit)
print(f"Number of coprime-multiplier classes: {len(classes)}")
for c in classes:
    rep = sorted(c)[0]
    print(f"  Class size {len(c)}, rep {rep}")

print("\n(31, 6, 1): full (a*S + b) orbits with any a")
classes2 = num_orbits(N, k, isomorphism_orbit_full)
print(f"Number of full orbits: {len(classes2)}")
for c in classes2:
    rep = sorted(c)[0]
    print(f"  Class size {len(c)}, rep {rep}")

print()
print("="*72)
print("(57, 8, 1): coprime-multiplier orbits")
print("="*72)
N, k = 57, 8
classes = num_orbits(N, k, multiplier_orbit)
print(f"Number of coprime-multiplier classes: {len(classes)}")
for c in classes:
    rep = sorted(c)[0]
    print(f"  Class size {len(c)}, rep {rep}")

print()
print("="*72)
print("(73, 9, 1): coprime-multiplier orbits — Singer q=8 (q=2^3)")
print("="*72)
N, k = 73, 9
classes = num_orbits(N, k, multiplier_orbit)
print(f"Number of coprime-multiplier classes: {len(classes)}")
for c in classes:
    rep = sorted(c)[0]
    print(f"  Class size {len(c)}, rep {rep}")
