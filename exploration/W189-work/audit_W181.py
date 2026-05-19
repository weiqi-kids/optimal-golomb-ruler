#!/usr/bin/env python3
"""
W189 — Audit W181's claimed Sidon witnesses.

W181 claimed:
  N=25, |S|=8: [1, 2, 3, 5, 9, 15, 20, 25]
  N=30, |S|=8: [1, 5, 7, 8, 9, 20, 25, 30]
  N=35, |S|=9: [1, 2, 3, 5, 9, 16, 25, 30, 35]
  N=40, |S|=9: [6, 7, 8, 10, 14, 21, 30, 35, 40]
  N=45, |S|=9: [6, 7, 8, 10, 14, 21, 30, 35, 40]
  N=50, |S|=10: [3, 6, 9, 13, 15, 17, 28, 33, 49, 50]
  N=100, |S|=13: [3, 8, 24, 36, 49, 60, 71, 80, 90, 94, 97, 98, 100]

Check each under three definitions:
  Def 1 (weak-sum):    sums a+b, a<b distinct.
  Def 2 (diff-distinct / Sidon): differences a-b nonzero distinct.
  Def 3 (strict B_2):  sums a+b, a<=b distinct (includes 2a).

For SETS: Def 2 == Def 3, both stricter than Def 1.
"""

from itertools import combinations

W181_WITNESSES = {
    25: [1, 2, 3, 5, 9, 15, 20, 25],
    30: [1, 5, 7, 8, 9, 20, 25, 30],
    35: [1, 2, 3, 5, 9, 16, 25, 30, 35],
    40: [6, 7, 8, 10, 14, 21, 30, 35, 40],
    45: [6, 7, 8, 10, 14, 21, 30, 35, 40],
    50: [3, 6, 9, 13, 15, 17, 28, 33, 49, 50],
    100: [3, 8, 24, 36, 49, 60, 71, 80, 90, 94, 97, 98, 100],
}

def is_weak_sum(S):
    """Def 1: all a+b with a<b distinct (allows 2a not separate)."""
    sums = set()
    for a, b in combinations(sorted(set(S)), 2):
        s = a + b
        if s in sums:
            return False, (a, b, s)
        sums.add(s)
    return True, None

def is_diff_distinct(S):
    """Def 2: all nonzero differences distinct (true Sidon)."""
    S = sorted(set(S))
    diffs = set()
    for a, b in combinations(S, 2):
        d = b - a  # positive
        if d in diffs:
            return False, (a, b, d)
        diffs.add(d)
    return True, None

def is_strict_B2(S):
    """Def 3: all sums a+b with a<=b distinct (forbids 2a = b+c)."""
    S = sorted(set(S))
    sums = {}
    # 2a sums
    for a in S:
        s = 2*a
        if s in sums:
            return False, (a, a, sums[s], 's=2a collision')
        sums[s] = (a, a)
    for a, b in combinations(S, 2):
        s = a + b
        if s in sums:
            other = sums[s]
            return False, (a, b, other, f'a+b collision with {other}')
        sums[s] = (a, b)
    return True, None

def explicit_collisions(S):
    """Find ALL (a,b)(c,d) pairs with a+b = c+d, a<=b, c<=d, {a,b}!={c,d}."""
    S = sorted(set(S))
    sum_to_pairs = {}
    # Include 2a
    for a in S:
        sum_to_pairs.setdefault(2*a, []).append((a, a))
    for a, b in combinations(S, 2):
        sum_to_pairs.setdefault(a+b, []).append((a, b))
    cols = []
    for s, ps in sum_to_pairs.items():
        if len(ps) > 1:
            cols.append((s, ps))
    return cols

if __name__ == '__main__':
    print("=" * 75)
    print("W189 audit of W181 SAT witnesses")
    print("=" * 75)
    for N, S in W181_WITNESSES.items():
        w_ok, w_info = is_weak_sum(S)
        d_ok, d_info = is_diff_distinct(S)
        s_ok, s_info = is_strict_B2(S)
        print(f"\nN={N}, |S|={len(S)}: {S}")
        print(f"  Def 1 weak-sum (a<b sums distinct):     {w_ok}")
        if not w_ok: print(f"     collision: {w_info}")
        print(f"  Def 2 diff-distinct (true Sidon):       {d_ok}")
        if not d_ok: print(f"     collision: {d_info}")
        print(f"  Def 3 strict B_2 (a<=b sums distinct):  {s_ok}")
        if not s_ok: print(f"     collision: {s_info}")
        cols = explicit_collisions(S)
        if cols:
            print(f"  ALL sum-collisions (strict-B_2 violations): {len(cols)}")
            for s, ps in cols[:3]:
                print(f"    sum {s} = {ps}")
