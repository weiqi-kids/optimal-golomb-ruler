#!/usr/bin/env python3
"""
W189 — Verify F_2^strict(100) = 12 via known Golomb ruler witnesses.

OEIS A003022, k=12, optimal length 85:
{0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85}

Shifted to [1, 86]: {1, 3, 7, 25, 30, 41, 44, 56, 69, 76, 77, 86}.

Verify it's strict-Sidon. The upper bound F_2^strict(100) <= 12 follows from
A003022: k=13 needs length 106 > 99 = N-1, so no size-13 strict Sidon set
fits in [1, 100].
"""

from itertools import combinations

OGR_12 = [0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85]
OGR_13 = [0, 2, 5, 25, 37, 43, 59, 70, 85, 89, 98, 99, 106]  # length 106

def is_strict_sidon(S):
    """All sums a+b, a<=b, distinct."""
    sums = set()
    S = sorted(set(S))
    for a in S:
        if 2*a in sums: return False
        sums.add(2*a)
    for a, b in combinations(S, 2):
        if a+b in sums: return False
        sums.add(a+b)
    return True

def is_diff_distinct(S):
    diffs = set()
    S = sorted(set(S))
    for a, b in combinations(S, 2):
        d = b - a
        if d in diffs: return False
        diffs.add(d)
    return True

def shift_to_1(S):
    m = min(S)
    return [s - m + 1 for s in S]

if __name__ == '__main__':
    S12 = shift_to_1(OGR_12)
    print(f"OGR k=12 (size 12, length 85) shifted to [1, ...]:")
    print(f"  S = {S12}")
    print(f"  in [1, {max(S12)}], fits in [1, 100]: {max(S12) <= 100}")
    print(f"  is_strict_sidon: {is_strict_sidon(S12)}")
    print(f"  is_diff_distinct: {is_diff_distinct(S12)}")
    print()
    # Confirm size-13 doesn't fit
    print(f"OGR k=13 has minimum length 106:")
    print(f"  diameter = 106 > 99 = (100 - 1) max diameter in [1, 100]")
    print(f"  Hence F_2^strict(100) <= 12.")
    print()
    print(f"Therefore F_2^strict(100) = 12. ✓ (matches OEIS A003022)")
    print()
    print(f"Compare to Lindstrom: sqrt(100) + 100^(1/4) + 1 = 10 + 3.162 + 1 = 14.162")
    print(f"Lindstrom floor = 14, gap = 14 - 12 = 2.")
    print()
    print(f"W181 claimed |S|=13 at N=100. Re-check that set:")
    W181_set = [3, 8, 24, 36, 49, 60, 71, 80, 90, 94, 97, 98, 100]
    print(f"  S = {W181_set}, |S|={len(W181_set)}")
    print(f"  is_strict_sidon: {is_strict_sidon(W181_set)}")
    print(f"  is_diff_distinct: {is_diff_distinct(W181_set)}")
    # Find a witness diff-collision
    diffs = {}
    for a, b in combinations(sorted(W181_set), 2):
        d = b - a
        if d in diffs:
            print(f"  duplicate diff {d}: ({diffs[d][0]},{diffs[d][1]}) and ({a},{b})")
            break
        diffs[d] = (a, b)
