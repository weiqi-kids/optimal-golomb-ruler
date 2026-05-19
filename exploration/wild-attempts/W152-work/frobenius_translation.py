"""For each Sidon S, find the translation t such that |Q_q(S-t)| is maximal.

This is the translation-invariant version: max over translates of the
Frobenius-fixed-set size. Singer should have max equal to k = q+1; random
Sidons should have max equal to something much smaller.

This is a TRUE Galois rigidity index for Sidon, in the spirit of W149's
Target 4 suggestion.
"""

import numpy as np
import math, random
import sys
sys.path.insert(0, '/root/proof/optimal-golomb-ruler/exploration/wild-attempts/W152-work')
from singer import singer_set, verify_perfect_diff_set
from weighted_spectral import random_sidon, build_W_frobenius_pair, spectrum


def Q_q_over_translates(S, n, q):
    """max_t |{s in S-t : q*s in S-t mod n}|."""
    best = 0
    best_t = None
    for t in range(n):
        St = [(s - t) % n for s in S]
        Stset = set(St)
        cnt = sum(1 for s in St if (q*s) % n in Stset)
        if cnt > best:
            best = cnt
            best_t = t
    return best, best_t


def all_galois_powers_count(S, n):
    """For each multiplier m coprime to n, count |Q_m(S)| over all translates."""
    results = {}
    for m in range(1, n):
        if math.gcd(m, n) != 1: continue
        b, _ = Q_q_over_translates(S, n, m)
        results[m] = b
    return results


def galois_rigidity_index(S, n):
    """Number of multipliers m in (Z/n)* with |Q_m(S-t)| = |S| for some t.

    These are the Singer-style multipliers fixing the set.
    """
    k = len(S)
    results = all_galois_powers_count(S, n)
    return sum(1 for m,v in results.items() if v == k), results


if __name__ == "__main__":
    random.seed(2024)
    for q in [3, 5, 7]:
        n = q*q + q + 1
        k = q + 1
        S_singer = singer_set(q)
        print(f"\n--- q={q}, N={n}, k={k} ---")
        print(f"  Singer = {S_singer}")
        Sb, Stb = Q_q_over_translates(S_singer, n, q)
        print(f"  Singer best |Q_q(S-t)| = {Sb} at t={Stb}")
        rig, mults = galois_rigidity_index(S_singer, n)
        # m=1 always gives k (identity)
        nontriv_full = [m for m,v in mults.items() if v == k and m != 1]
        print(f"  Singer rigidity index (number of m with |Q_m(S-t)| = k for some t) = {rig}")
        print(f"  Singer nontrivial full-Galois multipliers = {nontriv_full[:20]}")

        # random
        rand_rigs = []
        for _ in range(20):
            S = random_sidon(n, k)
            if S is None: continue
            if tuple(S) == tuple(S_singer): continue
            rig, mults = galois_rigidity_index(S, n)
            rand_rigs.append(rig)
        print(f"  Random rigidity indices: min={min(rand_rigs)}, max={max(rand_rigs)}, "
              f"avg={np.mean(rand_rigs):.2f}, count={len(rand_rigs)}")
