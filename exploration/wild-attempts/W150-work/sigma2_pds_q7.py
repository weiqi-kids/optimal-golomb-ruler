"""Faster enumeration at q=7, N=57, k=8.

Use B_2[1] / Sidon search optimized. Only need to identify ALL cyclic PDS up to
translation+reflection. The Singer construction gives one; others exist (the
total number for q=7 is known to be 6 (3 ineq up to multiplier), with multiplier
group of order phi(N) acting).
"""
import itertools, time
from sigma2_collapse import is_sidon_cyc, canon_trans_refl
from sigma2_PDS_31_6 import (
    sigma2_R2_cyclic, sigma2_R5_cyclic, sigma2_R6_cyclic,
)
from sigma2_collapse import sigma2_R1_cyclic
from collections import Counter


def find_all_pds_smart(N, k, time_limit=600):
    """Build Sidon set incrementally; prune by partial-difference uniqueness."""
    # Place 0 and 1 wlog (every PDS contains 0 and a translate so that 1 in S).
    # Actually we just fix 0 in S, then search.
    classes = set()
    t0 = time.time()

    def extend(S, used_diffs):
        if time.time() - t0 > time_limit:
            return
        if len(S) == k:
            # check PDS: every nonzero mod N appears exactly once
            if len(used_diffs) == k * (k - 1):  # should equal N - 1
                c = canon_trans_refl(S, N)
                classes.add(c)
            return
        max_s = S[-1]
        for s in range(max_s + 1, N):
            new_diffs = set()
            ok = True
            for prev in S:
                d1 = (s - prev) % N
                d2 = (prev - s) % N
                if d1 in used_diffs or d2 in used_diffs or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if ok:
                S.append(s)
                used_diffs.update(new_diffs)
                extend(S, used_diffs)
                S.pop()
                used_diffs.difference_update(new_diffs)

    # also fix 1 ∈ S to break translation symmetry partially
    S = [0, 1]
    used_diffs = {1, (N - 1) % N}
    extend(S, used_diffs)
    return classes


def main():
    for (N, k) in [(57, 8), (73, 9)]:
        t0 = time.time()
        classes = find_all_pds_smart(N, k, time_limit=900)
        print(f"\nN={N}, k={k}: classes (with 0,1 ∈ S): {len(classes)}, time: {time.time()-t0:.1f}s")
        sig_R1 = Counter()
        sig_R2 = Counter()
        sig_R5 = Counter()
        sig_R6 = Counter()
        for S in classes:
            sig_R1[sigma2_R1_cyclic(S, N)] += 1
            sig_R2[sigma2_R2_cyclic(S, N)] += 1
            sig_R5[sigma2_R5_cyclic(S, N)] += 1
            sig_R6[sigma2_R6_cyclic(S, N)] += 1
        print(f"  sigma_2 R1 distinct: {len(sig_R1)}, sizes: {sorted(sig_R1.values(), reverse=True)}")
        print(f"  sigma_2 R2 distinct: {len(sig_R2)}, sizes: {sorted(sig_R2.values(), reverse=True)}")
        print(f"  sigma_2 R5 distinct: {len(sig_R5)}, sizes: {sorted(sig_R5.values(), reverse=True)}")
        print(f"  sigma_2 R6 distinct: {len(sig_R6)}, sizes: {sorted(sig_R6.values(), reverse=True)}")


if __name__ == "__main__":
    main()
