"""
W150 §1-§2. Precise definition and computation of sigma_2 (tower-spectrum at depth 2).

Per W148 §4.1:
  For a finite Sidon set S, sigma_m(S) := ( |Delta^(j)_*(S)|, histogram of Delta^(j)_*(S) )_{j=1..m}.

We work in the LINEAR (integer) setting first (which is what W148 §4 uses for [N]),
then ALSO in the cyclic Z/N setting to test the W149 PDS warning at (31, 6).

Two reasonable readings of "level-j path-tower":

  (A) "Symmetric difference tower" reading (consistent with W142):
      Delta^(j)_*(S) = multiset of tuples (s_1 - s_2, s_2 - s_3, ..., s_j - s_{j+1})
      where (s_1, ..., s_{j+1}) is a path (all distinct) in S.

  (B) "Iterated differences" reading:
      Delta^(j)_*(S) is built recursively: Delta^(1)_*(S) is the multiset of nonzero
      diffs. Delta^(j)_*(S) is the multiset of nonzero diffs of Delta^(j-1)_*(S)
      (viewed as a multiset).

W148 §4.1 says sigma_m records "sizes and multiset histograms" — i.e. for each level j,
a HISTOGRAM (multiplicity profile). So sigma_2(S) is fully determined by
  ( histogram(Delta^(1)_*(S)),  histogram(Delta^(2)_*(S)) ).

Per W148 §4.3 Lemma 4.5, |Delta^(j)_*(S)| = k(k-1)^j — this matches (A), the path reading.
So we adopt (A).

For Sidon: |Delta^(1)_*(S)| = k(k-1), all distinct, so histogram(Delta^(1)_*) is
  "k(k-1) singletons, each appearing once" — value-set: the difference set.
For level-2 paths with all 3 vertices distinct: tuples (a-b, b-c). There are
  k(k-1)(k-2) such tuples. Each tuple in Z^2 has some multiplicity.

  sigma_2(S) := ( histogram_{Z}(Delta^(1)_*(S)),  histogram_{Z^2}(Delta^(2)_*(S)) ).

  In words: as a sorted tuple of multiplicity counts (an integer partition for level 1,
  and an integer partition for level 2). Histograms FORGET the actual differences,
  retaining only "how many distinct values appear, with what multiplicities".

For Sidon set: histogram at level 1 = (1, 1, ..., 1) with k(k-1) ones.
So sigma_1 is the SAME for all Sidon sets of size k! All distinction is in sigma_2.

That is exactly W148 Lemma 4.2 / 4.3's content: Singer makes BOTH levels uniform; generic
Sidon makes level 1 uniform (mandatory) but level 2 *might* be non-uniform.
"""
import itertools
from collections import Counter
from typing import Tuple


def delta1_multiset(S):
    """Multiset of (s_1 - s_2) for s_1 != s_2 in S. Size k(k-1)."""
    out = []
    for a, b in itertools.permutations(S, 2):
        out.append(a - b)
    return tuple(sorted(out))


def delta2_multiset(S):
    """Multiset of pairs (s_1 - s_2, s_2 - s_3) for paths (s_1, s_2, s_3) with all three distinct.

    Size k(k-1)(k-2)."""
    out = []
    for a, b, c in itertools.permutations(S, 3):
        out.append((a - b, b - c))
    return tuple(sorted(out))


def histogram_signature(multiset):
    """Return the histogram-of-multiplicities, i.e. the integer partition of |multiset|
    obtained by counting how many distinct values appear with each multiplicity.

    This is the 'shape' of the multiset, forgetting the actual values."""
    counts = Counter(multiset)
    multiplicity_profile = Counter(counts.values())
    # Sorted by multiplicity descending, then by frequency
    return tuple(sorted(multiplicity_profile.items()))


def value_multiplicity_partition(multiset):
    """Return the sorted tuple of multiplicities (the integer partition).
    For Sidon S at level 1, this is (1, 1, ..., 1) with k(k-1) ones."""
    counts = Counter(multiset)
    return tuple(sorted(counts.values(), reverse=True))


def sigma_2(S):
    """sigma_2(S) = (level-1 histogram, level-2 histogram)."""
    d1 = delta1_multiset(S)
    d2 = delta2_multiset(S)
    return (value_multiplicity_partition(d1), value_multiplicity_partition(d2))


def sigma_2_cyclic(S, N):
    """sigma_2 in Z/N: multiset of differences taken mod N."""
    d1 = tuple(sorted((a - b) % N for a, b in itertools.permutations(S, 2)))
    d2 = tuple(sorted(((a - b) % N, (b - c) % N) for a, b, c in itertools.permutations(S, 3)))
    return (value_multiplicity_partition(d1), value_multiplicity_partition(d2))


# Sanity test: Singer (q=2) S = {0, 1, 3} in Z/7, k=3
if __name__ == "__main__":
    S = (0, 1, 3)
    print("S =", S)
    print("Delta^1 (linear):", delta1_multiset(S))
    print("Delta^2 (linear):", delta2_multiset(S))
    print("sigma_2 (linear):", sigma_2(S))
    print("sigma_2 (cyclic mod 7):", sigma_2_cyclic(S, 7))

    # Singer q=3, N=13, S = {0,1,3,9}
    S = (0, 1, 3, 9)
    print()
    print("S =", S)
    print("sigma_2 (linear):", sigma_2(S))
    print("sigma_2 (cyclic mod 13):", sigma_2_cyclic(S, 13))
