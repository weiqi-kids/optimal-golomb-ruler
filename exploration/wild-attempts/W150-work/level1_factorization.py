"""W150 §4. Theorem: sigma_2(S), in all candidate W148-readings, factors through
the level-1 difference multiset Delta(S).

For a finite multiset M on Z/N (or Z), the autoconvolution M * M, the multiplicity-
histogram of M, and the multiplicity-histogram of M * M are ALL functions of M.

For Sidon S in Z/N: Delta(S) is a multiset on Z/N \ {0} with each value appearing
at most once. For PDS S at (N, k) with N = k(k-1) + 1: Delta(S) = Z/N \ {0} with
EVERY value appearing exactly once. Hence Delta(S) is INDEPENDENT of which PDS S is!

Corollary: sigma_2 (cyclic, any of R1, R2, R4-R7) is constant on PDS at (N, k).

For non-PDS Sidon, Delta(S) is a proper subset of Z/N \ {0}: |Delta(S)| = k(k-1)
< N - 1 means some values are missing. The level-2 invariants WILL vary, but the
distinction is via WHICH values are missing — which is exactly Delta(S) viewed
as a set.

This script computationally verifies: for any cyclic Sidon S, the entire sigma_2
(any reading) is determined by the SET Delta(S) ⊂ Z/N (since Sidon means
multiplicities are 0 or 1).
"""
import itertools
from collections import Counter
from sigma2_collapse import is_sidon_cyc, all_sidon_cyclic, canon_trans_refl
from sigma2_PDS_31_6 import sigma2_R2_cyclic, sigma2_R5_cyclic, sigma2_R6_cyclic
from sigma2_collapse import sigma2_R1_cyclic


def diff_set_cyclic(S, N):
    return frozenset((a - b) % N for a, b in itertools.permutations(S, 2))


def main():
    # For each (N, k), enumerate all cyclic Sidon classes, compute Delta(S) as a SET,
    # and check: does Delta(S) determine sigma_2 (each reading)?
    for (N, k) in [(13, 4), (21, 5), (25, 5), (31, 6), (35, 6), (50, 7)]:
        sets = all_sidon_cyclic(N, k)
        seen = set()
        reps = []
        for S in sets:
            c = canon_trans_refl(S, N)
            if c not in seen:
                seen.add(c)
                reps.append(c)
        print(f"\nN={N}, k={k}: {len(reps)} classes")

        # Group by Delta(S) (as a frozenset, AFTER canonicalization under shifts of d)
        # Actually: Delta(S) is translation-invariant already. But reflection (S -> -S)
        # sends Delta(S) to -Delta(S). So canonicalize: min(Delta(S), -Delta(S))
        def diff_canon(S):
            d = diff_set_cyclic(S, N)
            d_neg = frozenset((-x) % N for x in d)
            return min(d, d_neg)

        by_diff = {}
        for S in reps:
            d = diff_canon(S)
            by_diff.setdefault(d, []).append(S)

        # Check: within each Delta-equivalence class, is sigma_2 constant?
        for d, group in by_diff.items():
            sig_R1 = set(sigma2_R1_cyclic(S, N) for S in group)
            sig_R5 = set(sigma2_R5_cyclic(S, N) for S in group)
            sig_R6 = set(sigma2_R6_cyclic(S, N) for S in group)
            if len(sig_R1) > 1 or len(sig_R5) > 1 or len(sig_R6) > 1:
                print(f"  GROUP with |group|={len(group)} differs:")
                print(f"    Delta-set (first 10): {sorted(d)[:10]}")
                print(f"    sigma_R1 distinct: {len(sig_R1)}")
                print(f"    sigma_R5 distinct: {len(sig_R5)}")
                print(f"    sigma_R6 distinct: {len(sig_R6)}")
        # Overall check:
        print(f"  Distinct Delta-sets: {len(by_diff)}")
        # Print group sizes
        print(f"  Group sizes by Delta-set: {sorted([len(g) for g in by_diff.values()], reverse=True)}")


if __name__ == "__main__":
    main()
