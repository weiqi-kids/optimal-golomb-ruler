"""W150 §6. sigma_2 behavior near the sub-Lindström threshold.

W148 §4.4 (H-Spec) is about k = floor(sqrt(N)) + 1. We confirm: for various N,
this regime still has sigma_2 (R1) constant on all Sidon size-k sets.

We use linear (integer) Sidon, S ⊂ [0, N-1].
"""
import itertools, math
from collections import Counter
from sigma2_collapse import is_sidon_int, all_sidon_sets_int, canon_trans_refl_int
from sigma2_linear_full import sigma2_R1_int, delta1_set


def main():
    print(f"{'N':>5} {'k':>3} {'|F_N,k|':>10} {'|F/orbits|':>12} {'#R1':>5} {'#diffSet':>10}")
    for N in [10, 15, 20, 25, 30, 35, 40, 45, 50]:
        k = int(math.isqrt(N)) + 1  # try k = floor(sqrt(N))+1
        if k * (k - 1) > N:  # can't fit Sidon of size k
            continue
        sets = all_sidon_sets_int(N, k)
        seen = set()
        reps = []
        for S in sets:
            c = canon_trans_refl_int(S)
            if c not in seen:
                seen.add(c)
                reps.append(c)
        if not reps:
            continue

        c_R1 = Counter(sigma2_R1_int(S) for S in reps)
        c_set = Counter(delta1_set(S) for S in reps)
        print(f"{N:>5} {k:>3} {len(sets):>10} {len(reps):>12} {len(c_R1):>5} {len(c_set):>10}")


if __name__ == "__main__":
    main()
