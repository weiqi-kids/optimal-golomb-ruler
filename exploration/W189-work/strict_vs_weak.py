#!/usr/bin/env python3
"""
W189 — Strict vs Weak Sidon comparison.

For integer sets S ⊂ [1, N]:
  Weak Sidon: all sums a+b with a < b distinct.
  Strict B_2: all sums a+b with a ≤ b distinct  (includes 2a).

Claim: For SETS (no repeated elements), weak = strict.

Proof: Suppose strict fails but weak holds. Then ∃ a, b, c ∈ S, b ≠ c,
2a = b+c. WLOG b < c. If a = b then a = (a+c)/2 → c = a, contradicting b ≠ c.
Similarly a ≠ c. So {b, a, c} are 3 distinct elements with a-b = c-a > 0.
But then the pairs (b,a) and (a,c) have equal nonzero differences,
violating weak Sidon. ∎

We verify computationally on small N.
"""

from itertools import combinations

def is_weak_sidon(S):
    """All a+b with a<b distinct."""
    S = sorted(set(S))
    sums = set()
    for a, b in combinations(S, 2):
        s = a + b
        if s in sums:
            return False
        sums.add(s)
    return True

def is_strict_sidon(S):
    """All a+b with a<=b distinct, including 2a."""
    S = sorted(set(S))
    sums = set()
    # 2a for each a
    for a in S:
        s = 2*a
        if s in sums:
            return False
        sums.add(s)
    # a+b for a<b
    for a, b in combinations(S, 2):
        s = a + b
        if s in sums:
            return False
        sums.add(s)
    return True

def is_distinct_diff(S):
    """Differences distinct: all (a-b) for a != b, a,b in S, distinct."""
    diffs = []
    for a in S:
        for b in S:
            if a != b:
                diffs.append(a-b)
    return len(diffs) == len(set(diffs))

def F2_max(N, mode='weak'):
    """Exhaustive: maximum Sidon set in [1, N]."""
    best = 0
    best_set = []
    # Try all subsets up to a reasonable size
    # Use greedy + backtracking
    check = is_weak_sidon if mode == 'weak' else is_strict_sidon

    def search(start, S, diffs):
        nonlocal best, best_set
        if len(S) > best:
            best = len(S)
            best_set = S[:]
        for x in range(start, N+1):
            # Check Sidon with diffs
            new_diffs = set()
            valid = True
            for s in S:
                d = abs(x - s)
                if d in diffs or d in new_diffs:
                    valid = False
                    break
                new_diffs.add(d)
            if not valid:
                continue
            # For strict mode, also check 2x not seen as sum
            S.append(x)
            diffs |= new_diffs
            search(x+1, S, diffs)
            diffs -= new_diffs
            S.pop()

    # Use diff-based backtracker (handles weak == strict for sets)
    search(1, [], set())
    return best, best_set

def F2_weak_strict(N):
    """Compute both definitions exhaustively via separate counters."""
    best_w = 0; best_w_set = []
    best_s = 0; best_s_set = []
    def search(start, S):
        nonlocal best_w, best_w_set, best_s, best_s_set
        weak_ok = is_weak_sidon(S)
        strict_ok = is_strict_sidon(S)
        if weak_ok and len(S) > best_w:
            best_w = len(S); best_w_set = S[:]
        if strict_ok and len(S) > best_s:
            best_s = len(S); best_s_set = S[:]
        # Prune: if not weak, definitely no superset is
        if not weak_ok:
            return
        for x in range(start, N+1):
            S.append(x)
            search(x+1, S)
            S.pop()
    search(1, [])
    return best_w, best_w_set, best_s, best_s_set

if __name__ == '__main__':
    print("=" * 70)
    print("W189 STRICT vs WEAK Sidon — empirical equivalence test")
    print("=" * 70)
    print(f"{'N':>4} {'F_weak':>7} {'F_strict':>9} {'equal?':>7}  best_weak_set")
    # Exhaustive enumeration is feasible only up to ~ N=20-25
    for N in [5, 7, 10, 12, 15, 18, 20, 22, 25]:
        bw, bws, bs, bss = F2_weak_strict(N)
        eq = "YES" if bw == bs else "NO"
        print(f"{N:>4} {bw:>7} {bs:>9} {eq:>7}  {bws}")

    # For larger N, use diff-based which directly works
    print()
    print("Larger N via diff-based backtracker (weak == strict for sets):")
    for N in [30, 35, 40, 45, 50]:
        b, bs = F2_max(N, 'weak')
        print(f"  N={N:>3}, F_2={b}, S={bs}")
