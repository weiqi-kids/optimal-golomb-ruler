"""W150 §5. For linear Sidon S ⊂ [0, N], compute sigma_2 fully.

For linear (integer) Sidon, |Delta(S)| = k(k-1), all distinct values in Z\{0}.
The multiset Delta(S) viewed in Z is determined by the SET Delta(S) ⊂ Z.

Question: How discriminating is Delta(S) as a set?  This is the
HOMOMETRIC SET problem (W110): two sets with same difference set are 'homometric'.
For Sidon, homometry forces a very strong equivalence relation.

Concretely:
  - sigma_2 (R1 linear) factors through Delta(S) (the SET).
  - For Sidon, two sets share Delta iff they are 'tower-2-equivalent' in W142 sense.
  - W142 §5.2 shows: tower-2-equivalence = translation + reflection.

So for LINEAR Sidon: |[S]_sigma_2| = 1 in W148 reading, because sigma_2 is constant.

This is the data we already saw. Let me CONFIRM by enumerating and printing the
actual sigma_2 values.
"""
import itertools
from collections import Counter
from sigma2_collapse import is_sidon_int, all_sidon_sets_int, canon_trans_refl_int


def delta1_set(S):
    return frozenset(a - b for a, b in itertools.combinations(S, 2))


def delta1_multiset_int(S):
    return tuple(sorted(a - b for a, b in itertools.permutations(S, 2)))


def sigma2_R1_int(S):
    d1 = Counter(a - b for a, b in itertools.permutations(S, 2))
    d2 = Counter((a - b, b - c) for a, b, c in itertools.permutations(S, 3))
    return (tuple(sorted(d1.values(), reverse=True)),
            tuple(sorted(d2.values(), reverse=True)))


def sigma2_R8_int(S):
    """Reading R8 (W110-style): partition of difference set Delta(S) ⊂ Z by signed value,
    represented as sorted multiset of (sign, abs(d))."""
    d1 = sorted(a - b for a, b in itertools.permutations(S, 2))
    return tuple(d1)


def sigma2_R9_int(S):
    """R9: the ENTIRE level-1 multiset as ordered tuple, plus the LEVEL-2 multiset."""
    d1 = tuple(sorted(a - b for a, b in itertools.permutations(S, 2)))
    d2 = tuple(sorted((a - b, b - c) for a, b, c in itertools.permutations(S, 3)))
    return (d1, d2)


def main():
    for (N, k) in [(13, 4), (21, 5), (25, 5), (31, 6), (35, 6)]:
        sets = all_sidon_sets_int(N, k)
        seen = set()
        reps = []
        for S in sets:
            c = canon_trans_refl_int(S)
            if c not in seen:
                seen.add(c)
                reps.append(c)

        # sigma_2 (W148 R1 reading: multiplicity histograms)
        c_R1 = Counter(sigma2_R1_int(S) for S in reps)
        # the diff SET (W142 §5.2 reconstruction object)
        c_set = Counter(delta1_set(S) for S in reps)
        # the ENTIRE level-1 multiset (which equals the diff set for Sidon)
        c_R8 = Counter(sigma2_R8_int(S) for S in reps)
        # R9: full level-2 multiset (proper tower-2)
        c_R9 = Counter(sigma2_R9_int(S) for S in reps)

        print(f"\nN={N}, k={k}: {len(reps)} classes")
        print(f"  sigma_2 (R1 histogram-only): {len(c_R1)} distinct, sizes: {sorted(c_R1.values(), reverse=True)[:5]}...")
        print(f"  diff-SET (R8): {len(c_set)} distinct, sizes: {sorted(c_set.values(), reverse=True)[:5]}...")
        print(f"  full level-2 multiset (R9): {len(c_R9)} distinct, sizes: {sorted(c_R9.values(), reverse=True)[:5]}...")


if __name__ == "__main__":
    main()
