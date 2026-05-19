#!/usr/bin/env python3
"""
W189 — Strict Sidon SAT encoding.

Standard Sidon = diff-distinct = strict B_2:
  All nonzero differences a-b (a,b ∈ S) are distinct.
  Equivalently, all sums a+b with a ≤ b are distinct.

The W181 encoding missed clauses of form:
  2a = b+c  with a, b, c distinct, b < c.

We add those.
"""

from pysat.solvers import Glucose4, Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from itertools import combinations
import time

def build_strict_sidon_cnf(N, K):
    """
    Build CNF for: ∃ Sidon S ⊂ [1,N] with |S| ≥ K under strict B_2.

    Variables: x_1, ..., x_N (1-indexed).
    """
    cnf = CNF()

    # Sidon clauses: all (a,b,c,d) with 1<=a<=b<=N, 1<=c<=d<=N,
    # (a,b) lex-less than (c,d), a+b = c+d.
    sum_to_pairs = {}
    for a in range(1, N+1):
        sum_to_pairs.setdefault(2*a, []).append((a, a))
    for a in range(1, N+1):
        for b in range(a+1, N+1):
            sum_to_pairs.setdefault(a+b, []).append((a, b))

    nclauses_strict = 0
    nclauses_weak = 0  # for comparison

    for s, ps in sum_to_pairs.items():
        for i in range(len(ps)):
            for j in range(i+1, len(ps)):
                a, b = ps[i]
                c, d = ps[j]
                # Forbid all four being in S simultaneously
                lits = set()
                for v in [a, b, c, d]:
                    lits.add(-v)
                clause = list(lits)
                cnf.append(clause)
                nclauses_strict += 1
                if a != b and c != d:
                    nclauses_weak += 1

    # Cardinality: at least K vars true
    card = CardEnc.atleast(lits=list(range(1, N+1)), bound=K,
                           encoding=EncType.seqcounter, top_id=N)
    for c in card.clauses:
        cnf.append(c)

    # Reflection symmetry: at least one x_i with i <= (N+1)//2
    cnf.append(list(range(1, (N+1)//2 + 1)))

    return cnf, nclauses_strict, nclauses_weak

def solve_strict(N, K, time_limit=120, solver='g4'):
    cnf, ns, nw = build_strict_sidon_cnf(N, K)
    if solver == 'g4':
        S = Glucose4()
    else:
        S = Cadical153()
    for c in cnf.clauses:
        S.add_clause(c)
    t0 = time.time()
    res = S.solve()
    t = time.time() - t0
    if res:
        model = S.get_model()
        sset = [i for i in range(1, N+1) if model[i-1] > 0]
    else:
        sset = None
    S.delete()
    return res, sset, t, ns, nw

def verify_strict_B2(S):
    sums = set()
    S = sorted(set(S))
    for a in S:
        if 2*a in sums: return False
        sums.add(2*a)
    for a, b in combinations(S, 2):
        if a+b in sums: return False
        sums.add(a+b)
    return True

def verify_weak_sum(S):
    sums = set()
    for a, b in combinations(sorted(set(S)), 2):
        if a+b in sums: return False
        sums.add(a+b)
    return True

if __name__ == '__main__':
    # Run for N in {15, 20, 25, 30, 35, 40, 45, 50}.
    # We binary-search K to find max strict B_2 size.

    print("=" * 80)
    print("W189 STRICT Sidon (B_2) SAT — correct encoding (forbids 2a = b+c)")
    print("=" * 80)
    print(f"{'N':>4} {'K':>3} {'res':>5} {'time':>6} {'clauses_str':>12} {'clauses_weak':>12}")

    results = {}
    for N in [10, 15, 20, 25, 30, 35, 40, 45, 50]:
        # Binary search: find max K with SAT
        K_lo, K_hi = 1, N
        max_K_sat = 0
        best_set = None
        # Linear search from below for safety
        for K in range(2, N+1):
            res, sset, t, ns, nw = solve_strict(N, K, time_limit=60)
            print(f"{N:>4} {K:>3} {str(res):>5} {t:>6.2f} {ns:>12} {nw:>12}")
            if res:
                max_K_sat = K
                best_set = sset
                # Verify
                assert verify_strict_B2(sset), f"FAILED strict verification at N={N}, K={K}: {sset}"
            else:
                # K_max found at K-1; stop scanning higher K (since UNSAT propagates monotonically)
                break
        results[N] = (max_K_sat, best_set)
        print(f"  >> N={N}: max strict B_2 size = {max_K_sat}, set = {best_set}")
        print()

    print("\n" + "=" * 80)
    print("SUMMARY: strict F_2(N) values")
    print("=" * 80)
    print(f"{'N':>4} {'F_strict':>10} {'Lindstrom':>10} {'gap':>5}  best set")
    import math
    for N, (k, s) in results.items():
        L = math.sqrt(N) + N**0.25 + 1
        Lf = math.floor(L)
        gap = Lf - k
        print(f"{N:>4} {k:>10} {Lf:>10} ({L:.3f}) {gap:>3}  {s}")
