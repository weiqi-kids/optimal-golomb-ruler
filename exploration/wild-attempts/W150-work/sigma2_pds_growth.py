"""W150 §3.3. The number of inequivalent cyclic PDS at (N, k) for prime-power q.

PDS at (N=q^2+q+1, k=q+1) exist whenever q is a prime power (Singer construction).
Number of inequivalent PDS in Z/N up to translation/reflection/multiplier:
  - q=2, N=7, k=3: 1
  - q=3, N=13, k=4: 1
  - q=4, N=21, k=5: 1
  - q=5, N=31, k=6: 5 (per W149)
  - q=7, N=57, k=8: ?
  - q=8, N=73, k=9: ?

The W149 data shows growth from 1 to 5 at q=5. Let me enumerate up to q=8.

Method: enumerate all cyclic Sidon k-sets in Z/N with N=k(k-1)+1, deduplicate
under translation + reflection in Z/N.
"""
import itertools, time
from collections import Counter
from sigma2_collapse import is_sidon_cyc, canon_trans_refl, all_sidon_cyclic
from sigma2_PDS_31_6 import (
    sigma2_R2_cyclic, sigma2_R4_cyclic, sigma2_R5_cyclic,
    sigma2_R6_cyclic, sigma2_R7_cyclic,
)
from sigma2_collapse import sigma2_R1_cyclic


def count_cyclic_pds(N, k, time_limit=300):
    """Count inequivalent cyclic PDS at (N, k). Only valid when N = k(k-1)+1."""
    assert N == k * (k - 1) + 1
    t0 = time.time()
    classes = set()
    count_raw = 0
    # All k-subsets of Z/N containing 0
    for combo in itertools.combinations(range(1, N), k - 1):
        S = (0,) + combo
        if not is_sidon_cyc(S, N):
            continue
        count_raw += 1
        c = canon_trans_refl(S, N)
        classes.add(c)
        if time.time() - t0 > time_limit:
            return None, count_raw, len(classes), True
    return classes, count_raw, len(classes), False


def main():
    print("=== Number of inequivalent cyclic PDS at (N, k) = (k(k-1)+1, k) ===")
    for q in [2, 3, 4, 5, 7]:
        if q < 2 or (q not in [2,3,4,5,7,8,9,11,13,16]):
            continue
        k = q + 1
        N = q * q + q + 1
        if N > 80:
            continue
        print(f"\nq={q}, N={N}, k={k}:")
        t0 = time.time()
        classes, raw, n_classes, timed_out = count_cyclic_pds(N, k, time_limit=120)
        print(f"  raw Sidon sets containing 0: {raw}, classes: {n_classes}, time: {time.time()-t0:.1f}s, timeout: {timed_out}")

        if classes is None:
            continue

        # Now check sigma_2 (R1) on these classes
        sig_classes_R1 = Counter()
        sig_classes_R2 = Counter()
        sig_classes_R5 = Counter()
        sig_classes_R6 = Counter()
        for S in classes:
            sig_classes_R1[sigma2_R1_cyclic(S, N)] += 1
            sig_classes_R2[sigma2_R2_cyclic(S, N)] += 1
            sig_classes_R5[sigma2_R5_cyclic(S, N)] += 1
            sig_classes_R6[sigma2_R6_cyclic(S, N)] += 1
        print(f"  sigma_2 R1 distinct: {len(sig_classes_R1)}, class sizes: {sorted(sig_classes_R1.values(), reverse=True)}")
        print(f"  sigma_2 R2 distinct: {len(sig_classes_R2)}, class sizes: {sorted(sig_classes_R2.values(), reverse=True)}")
        print(f"  sigma_2 R5 distinct: {len(sig_classes_R5)}, class sizes: {sorted(sig_classes_R5.values(), reverse=True)}")
        print(f"  sigma_2 R6 distinct: {len(sig_classes_R6)}, class sizes: {sorted(sig_classes_R6.values(), reverse=True)}")


if __name__ == "__main__":
    main()
