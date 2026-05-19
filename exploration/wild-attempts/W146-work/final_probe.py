"""
LAST PROBE: Conditional entropy of Singer-specific structure.

For a Sidon set, all m-step paths are distinct (Sidon implies all
nonzero path-diffs unique). So H_m is purely combinatorial in k.

But: PAIRWISE relations between paths can detect Singer structure.
E.g., consider the joint distribution of (d_1, d_m) for length-m paths.

For Singer: d_1 + d_2 + ... + d_m = sum of consecutive diffs.
This is a specific algebraic constraint via Gauss sums.

Variant H_m^{cumul}: entropy of (d_1, d_1+d_2, ..., d_1+...+d_m) = 
                    entropy of (s_{i_1}-s_{i_0}, ..., s_{i_m}-s_{i_0}).
For path-paths, this is the "displacement from start" trajectory.

For Sidon: each distinct-vertex path gives distinct trajectory (since
(s_{i_1}-s_{i_0}, ..., s_{i_m}-s_{i_0}) determines (s_{i_1}, ..., s_{i_m})
once s_{i_0} is fixed, by Sidon's pair-difference uniqueness).
So |support| = k(k-1)...(k-m), entropy = log of that, INDEPENDENT of S.

What about NOT-Sidon? Then the count varies. We probe this regime.

WHAT ABOUT THE "MISSING DIFFERENCES" structure?

For Singer of size q+1 in [0, q^2+q]: pairwise diffs hit every nonzero
residue mod (q^2+q+1) once. As INTEGERS, the diff multiset is
{d : 1 <= d <= q^2+q} = [1, N-1]... wait is that true? Let's check.
"""
import itertools
from collections import Counter
from singer2 import singer_set
from entropy3 import random_integer_sidon
import random

def int_diff_multiset(S):
    c = Counter()
    for a, b in itertools.combinations(S, 2):
        c[b-a] += 1
    return c

print("Integer pair-differences of Singer sets:")
for q in [3,5,7,11]:
    N = q*q+q+1
    S = singer_set(q)
    d = int_diff_multiset(S)
    diffs = sorted(d.keys())
    print(f"\nq={q}, N={N}: |S|={len(S)}, max(S)={max(S)}")
    print(f"  pair diffs: {diffs}")
    print(f"  range: [{min(diffs)}, {max(diffs)}], |diffs| = {len(diffs)}, k(k-1)/2 = {len(S)*(len(S)-1)//2}")
    # Compare to integer Sidon
    random.seed(q*7)
    Sr = random_integer_sidon(N, len(S))
    if Sr is not None:
        dr = int_diff_multiset(Sr)
        diffsr = sorted(dr.keys())
        print(f"  Random Sidon S={Sr}: pair diffs range = [{min(diffsr)}, {max(diffsr)}]")
        print(f"    diff set: {diffsr}")

# Check: are Singer's integer pair-diffs special?
print("\n\nSinger integer pair-diff support comparison:")
for q in [3,5,7]:
    S = singer_set(q)
    d = sorted(int_diff_multiset(S).keys())
    print(f"q={q}, Singer diffs: {d}")
    print(f"  diffs as set in [1, N-1]: missing = {[x for x in range(1, q*q+q+1) if x not in d]}")
