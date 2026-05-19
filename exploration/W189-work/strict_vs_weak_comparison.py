#!/usr/bin/env python3
"""
W189 — Strict vs Weak Sidon: compare F_2 values at N ∈ {50, 100, 150, 200}.

Uses:
- diff-set backtracker (correct strict Sidon) for ground truth.
- OEIS A003022 (optimal Golomb ruler lengths) for verification.
"""

import math
from itertools import combinations

# OEIS A003022: optimal Golomb ruler length for k marks
# k:    1 2 3 4 5  6  7  8  9 10 11  12  13  14  15  16  17  18  19  20  21
# Lk:   0 1 3 6 11 17 25 34 44 55 72  85 106 127 151 177 199 216 246 283 333
GOLOMB = {1:0, 2:1, 3:3, 4:6, 5:11, 6:17, 7:25, 8:34, 9:44, 10:55,
          11:72, 12:85, 13:106, 14:127, 15:151, 16:177, 17:199,
          18:216, 19:246, 20:283, 21:333, 22:356, 23:372, 24:425,
          25:480, 26:492, 27:553}

def F2_strict_OEIS(N):
    """Max k s.t. an optimal Golomb ruler of k marks fits in [1, N] (diameter N-1)."""
    return max(k for k, length in GOLOMB.items() if length <= N - 1)

def backtrack_strict_sidon(N, K, time_limit=300):
    """Find a strict Sidon (diff-distinct) set of size K in [1, N]. Returns set or None."""
    import time
    t0 = time.time()
    state = {'diffs': set(), 'S': [], 'found': None}
    def rec(start):
        if time.time() - t0 > time_limit:
            return 'TIMEOUT'
        if len(state['S']) >= K:
            state['found'] = state['S'][:]
            return True
        if N - start + 1 + len(state['S']) < K:
            return False
        for a in range(start, N+1):
            new_diffs = set()
            valid = True
            for s in state['S']:
                d = a - s
                if d in state['diffs'] or d in new_diffs:
                    valid = False
                    break
                new_diffs.add(d)
            if not valid: continue
            state['S'].append(a)
            state['diffs'].update(new_diffs)
            r = rec(a+1)
            if r is True:
                return True
            if r == 'TIMEOUT':
                return r
            state['S'].pop()
            state['diffs'] -= new_diffs
        return False
    r = rec(1)
    if r == 'TIMEOUT':
        return 'TIMEOUT'
    return state['found']

def backtrack_weak_sum_sidon(N, K, time_limit=300):
    """Find a weak-sum Sidon (sums a<b distinct) set of size K in [1, N]."""
    import time
    t0 = time.time()
    state = {'pair_sums': set(), 'S': [], 'found': None}
    def rec(start):
        if time.time() - t0 > time_limit:
            return 'TIMEOUT'
        if len(state['S']) >= K:
            state['found'] = state['S'][:]
            return True
        if N - start + 1 + len(state['S']) < K:
            return False
        for a in range(start, N+1):
            new_sums = set()
            valid = True
            for s in state['S']:
                ps = s + a
                if ps in state['pair_sums'] or ps in new_sums:
                    valid = False
                    break
                new_sums.add(ps)
            if not valid: continue
            state['S'].append(a)
            state['pair_sums'].update(new_sums)
            r = rec(a+1)
            if r is True: return True
            if r == 'TIMEOUT': return r
            state['S'].pop()
            state['pair_sums'] -= new_sums
        return False
    r = rec(1)
    if r == 'TIMEOUT': return 'TIMEOUT'
    return state['found']

def F2_strict_search(N, K_max=30, time_limit=600):
    """Linear search for max K with strict Sidon in [1, N]."""
    last_set = None
    for K in range(2, K_max+1):
        r = backtrack_strict_sidon(N, K, time_limit=time_limit)
        if r == 'TIMEOUT':
            return f'TIMEOUT at K={K}', last_set
        if r is None:
            return K-1, last_set
        last_set = r
    return K_max, last_set

def F2_weak_search(N, K_max=30, time_limit=600):
    """Linear search for max K with weak-sum Sidon in [1, N]."""
    last_set = None
    for K in range(2, K_max+1):
        r = backtrack_weak_sum_sidon(N, K, time_limit=time_limit)
        if r == 'TIMEOUT':
            return f'TIMEOUT at K={K}', last_set
        if r is None:
            return K-1, last_set
        last_set = r
    return K_max, last_set

if __name__ == '__main__':
    print("=" * 90)
    print("W189 — Strict vs Weak Sidon comparison")
    print("=" * 90)
    print(f"{'N':>4} {'F_strict(SAT)':>14} {'F_strict(OEIS)':>15} {'F_weak(BT)':>11} {'Lindstrom':>10} {'gap_str':>8} {'gap_wk':>7}")

    for N in [25, 30, 35, 40, 45, 50]:
        f_oeis = F2_strict_OEIS(N)
        # Get strict via SAT (already known from previous run)
        strict_results = {25:6, 30:7, 35:8, 40:8, 45:9, 50:9}
        f_str = strict_results[N]
        # Weak-sum
        w_size, w_set = F2_weak_search(N, K_max=14, time_limit=60)
        L = math.sqrt(N) + N**0.25 + 1
        Lf = math.floor(L)
        gap_str = Lf - f_str
        gap_wk = Lf - w_size if isinstance(w_size, int) else '?'
        print(f"{N:>4} {f_str:>14} {f_oeis:>15} {str(w_size):>11} {Lf:>5} ({L:.2f}) {gap_str:>8} {str(gap_wk):>7}")
        if isinstance(w_size, int) and w_size > 0:
            print(f"      weak-sum-Sidon witness: {w_set}")
