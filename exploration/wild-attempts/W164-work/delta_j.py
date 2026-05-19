"""Higher-order Delta^(j) check: same conclusion as Delta^(2)."""

from singer import singer_set, verify_sidon
from delta2 import random_sidon


def Delta_j_indexed_set(S, j, N=None):
    """Ordered j-tuples of DISTINCT index pairs (a_i, b_i) with a_i < b_i,
    mapped to differences. As SET in Z^j (or (Z/N)^j).

    For Sidon S, all differences distinct, so this is a bijection between
    j-tuples of distinct index pairs and the resulting tuple set.
    Hence |Delta^(j)_indexed(S)| = M*(M-1)*...*(M-j+1) where M = C(k,2),
    PURELY combinatorial.
    """
    k = len(S)
    idx = [(a, b) for a in range(k) for b in range(a+1, k)]
    M = len(idx)
    if j > M:
        return set()
    tuples = set()
    # Iterate ordered j-tuples of distinct index pairs
    def recurse(chosen, used):
        if len(chosen) == j:
            ds = tuple(((S[b]-S[a]) % N if N else S[b]-S[a]) for (a, b) in chosen)
            tuples.add(ds)
            return
        for i, p in enumerate(idx):
            if i in used:
                continue
            used.add(i)
            chosen.append(p)
            recurse(chosen, used)
            chosen.pop()
            used.remove(i)
    recurse([], set())
    return tuples


def fact_down(M, j):
    r = 1
    for i in range(j):
        r *= (M - i)
    return r


if __name__ == "__main__":
    print("=" * 80)
    print("Delta^(3) check (j=3): combinatorial determinism")
    print("=" * 80)

    print(f"{'q':>4} {'k':>4} {'|D+|':>6} {'M(M-1)(M-2)':>15} {'|Delta3_indexed| Singer':>25}")
    for q in [3, 5, 7]:  # j=3 is expensive
        N, S = singer_set(q)
        k = len(S)
        M = k*(k-1)//2
        D3 = Delta_j_indexed_set(S, 3, N=N)
        pred = fact_down(M, 3)
        print(f"{q:>4} {k:>4} {M:>6} {pred:>15} {len(D3):>25}")

    print()
    print("=" * 80)
    print("Delta^(2) on q=17, q=19 Singer (further validation)")
    print("=" * 80)
    from delta2 import Delta2_set, Delta2_4dist_set
    for q in [17, 19]:
        N, S = singer_set(q)
        k = len(S)
        d2 = Delta2_set(S, N=N)
        d2_4 = Delta2_4dist_set(S, N=N)
        M = k*(k-1)//2
        print(f"q={q}: k={k}, |Delta2_set|={len(d2)} (pred {M*(M-1)}), |Delta2_4dist|={len(d2_4)} (pred {M*(k-2)*(k-3)//2})")
