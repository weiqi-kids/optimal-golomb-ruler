"""
W164: $\Delta^{(2)}$ saturation analysis.

W164 definition (pair-of-differences, as set in Z^2 or (Z/N)^2):

    D+(S) = {s_j - s_i : i < j}                (positive differences set, size k(k-1)/2)
    Delta^(2)(S) = {(d1, d2) : d1, d2 in D+(S), d1 != d2}   (ordered pairs)

Trivial:
  - As multiset (with multiplicities): |D+|^2 - |D+| ~ k^4 / 4 - O(k^2)
  - As set in Z/N x Z/N: |Delta^(2)| <= |D+|*(|D+|-1) = O(k^4)
  - But always |Delta^(2)| <= N^2 if working in (Z/N)^2

Variants we compute:
  Delta2_ordered_pairs(S)     = |{(d1,d2) in D+ x D+ : d1 != d2}|         <- as multiset size
                              = |D+|*(|D+|-1)
  Delta2_set(S)               = |{(d1,d2) : d1,d2 in D+, d1 != d2}|       <- as set (always same as multiset
                                                                              since pairs of distinct elements
                                                                              from a set are already distinct)

Hmm: as ordered pairs from a SET D+, distinct pairs are automatically distinct as ordered pairs.
So |Delta^(2)| (as set in Z^2) = |D+|*(|D+|-1) trivially, no collapse possible.

So W155-γ as literally stated is trivially false: |Delta^(2)| = k(k-1)/2 * (k(k-1)/2 - 1) ~ k^4/4
exactly, for ANY Sidon S. There's no Sidon-blindness asymmetry to discover.

We re-interpret W155-γ as: maybe the original meant the set of pair-of-differences
where (i,j) != (k,l), i.e., from indices, possibly with repeats in differences.
But |D+|*(|D+|-1) is trivial.

Alternative interpretations to test:

(A) "Pair-of-differences with all 4 indices distinct":
    Delta2_4dist(S) = {(s_j - s_i, s_l - s_k) : i,j,k,l distinct, i<j, k<l}
    As multiset, size depends on collisions. As SET, size could be < (k(k-1)/2)^2.

(B) "Indexed pair Delta^(2)" with structural quadruple count:
    Delta2_struct(S) = {(s_j - s_i, s_l - s_k) : (i,j) != (k,l)} as SET in Z^2

(C) Pair-of-differences with sum-product structure (from W159 convention):
    Delta2_prod(S) = {(a-c)(b-d) : a,b,c,d in S distinct} -- multiplicative in F_p

We focus on (A) and (B), since (C) was handled by W159.

For (A): the set has size at most binom(k,4) * 3 (number of ways to split 4 points into
two pairs * 3 orderings) but as ordered pair it's at most (k(k-1)/2)^2.

Key invariant: is |Delta2_4dist(S)| as a SET in Z^2 different between Singer and random Sidon?
"""

import random
from itertools import combinations
from singer import singer_set, verify_sidon


def D_plus(S, N=None):
    """Set of positive differences. If N given, work in Z/N (so 'positive' uses j>i in index order)."""
    if N is None:
        return [S[j] - S[i] for i in range(len(S)) for j in range(i+1, len(S))]
    else:
        # In Z/N: use index-ordered, j > i
        return [(S[j] - S[i]) % N for i in range(len(S)) for j in range(i+1, len(S))]


def Delta2_set(S, N=None):
    """All ordered (d1, d2) with d1,d2 in D+, d1 != d2. As SET."""
    D = D_plus(S, N)
    D = list(set(D))  # Sidon => already distinct, but be safe
    pairs = set()
    for d1 in D:
        for d2 in D:
            if d1 != d2:
                pairs.add((d1, d2))
    return pairs


def Delta2_4dist_set(S, N=None):
    """All ordered (d1, d2) where d1 = s_j - s_i, d2 = s_l - s_k, with {i,j,k,l} all distinct
    and i<j, k<l. As SET in Z^2 (or (Z/N)^2)."""
    k = len(S)
    pairs = set()
    for i in range(k):
        for j in range(i+1, k):
            for kp in range(k):
                if kp in (i, j):
                    continue
                for lp in range(kp+1, k):
                    if lp in (i, j):
                        continue
                    if N is None:
                        d1 = S[j] - S[i]
                        d2 = S[lp] - S[kp]
                    else:
                        d1 = (S[j] - S[i]) % N
                        d2 = (S[lp] - S[kp]) % N
                    pairs.add((d1, d2))
    return pairs


def Delta2_indexed_set(S, N=None):
    """All ordered (d1, d2) where d1 = s_j - s_i, d2 = s_l - s_k, with (i,j) != (k,l),
    i<j, k<l (so (i,j), (k,l) both index pairs in lex order; can share an index).
    As SET in Z^2."""
    k = len(S)
    pairs = set()
    idx_pairs = [(i, j) for i in range(k) for j in range(i+1, k)]
    for (i, j) in idx_pairs:
        for (kp, lp) in idx_pairs:
            if (i, j) == (kp, lp):
                continue
            if N is None:
                d1 = S[j] - S[i]
                d2 = S[lp] - S[kp]
            else:
                d1 = (S[j] - S[i]) % N
                d2 = (S[lp] - S[kp]) % N
            pairs.add((d1, d2))
    return pairs


def Delta2_full_multiset_size(S, N=None):
    """All ordered (s_j-s_i, s_l-s_k) where (i,j) != (k,l), i,j distinct, k,l distinct.
    Indices can overlap (e.g. i=k allowed if j != l).
    Count as SET in Z^2 (or Z/N x Z/N).

    Here we use ORDERED index pairs (so (i,j) and (j,i) both count, giving negative differences too).
    """
    k = len(S)
    pairs = set()
    for i in range(k):
        for j in range(k):
            if i == j: continue
            for kp in range(k):
                for lp in range(k):
                    if kp == lp: continue
                    if (i,j) == (kp,lp): continue
                    if N is None:
                        d1 = S[j] - S[i]
                        d2 = S[lp] - S[kp]
                    else:
                        d1 = (S[j] - S[i]) % N
                        d2 = (S[lp] - S[kp]) % N
                    pairs.add((d1, d2))
    return len(pairs)


def Delta_j_set(S, j, N=None):
    """Higher-order Delta^(j): all j-tuples of differences (d_1, ..., d_j) where
    the d_i come from index pairs (a_i, b_i), all index pairs distinct, lex-ordered.
    As SET in Z^j (or (Z/N)^j)."""
    k = len(S)
    idx_pairs = [(a, b) for a in range(k) for b in range(a+1, k)]
    n_idx = len(idx_pairs)
    if j > n_idx:
        return set()
    tuples = set()
    # Enumerate ordered j-tuples of DISTINCT index pairs
    # This can be very large; we use combinations + permutations? Actually
    # the problem says "ordered tuple of pairs all distinct".
    # For numerical feasibility we limit to j=2, j=3 and small k.
    if j == 2:
        return Delta2_indexed_set(S, N)
    elif j == 3:
        for (i1, j1) in idx_pairs:
            for (i2, j2) in idx_pairs:
                if (i1, j1) == (i2, j2):
                    continue
                for (i3, j3) in idx_pairs:
                    if (i3, j3) in [(i1, j1), (i2, j2)]:
                        continue
                    if N is None:
                        d = (S[j1]-S[i1], S[j2]-S[i2], S[j3]-S[i3])
                    else:
                        d = ((S[j1]-S[i1])%N, (S[j2]-S[i2])%N, (S[j3]-S[i3])%N)
                    tuples.add(d)
        return tuples
    else:
        raise NotImplementedError("j > 3 too expensive")


# Random Sidon set generator (small N)
def random_sidon(N, k, max_attempts=20000):
    """Random greedy Sidon in Z/N of target size k. Returns S or None."""
    best = None
    for attempt in range(max_attempts):
        S = []
        diffs = set()
        candidates = list(range(N))
        random.shuffle(candidates)
        for c in candidates:
            ok = True
            for s in S:
                d1 = (c - s) % N
                d2 = (s - c) % N
                if d1 in diffs or d2 in diffs:
                    ok = False
                    break
            if ok:
                for s in S:
                    diffs.add((c - s) % N)
                    diffs.add((s - c) % N)
                S.append(c)
                if len(S) == k:
                    Sret = sorted(S)
                    # Verify
                    if verify_sidon(Sret, N):
                        return Sret
        if best is None or len(S) > len(best):
            best = list(S)
    return None


def report(label, S, N=None):
    k = len(S)
    Dp = D_plus(S, N)
    nDp = len(set(Dp))
    d2_set = Delta2_set(S, N)
    d2_4dist = Delta2_4dist_set(S, N)
    d2_idx = Delta2_indexed_set(S, N)
    d2_full = Delta2_full_multiset_size(S, N)
    print(f"{label}: k={k}, |D+|={nDp}")
    print(f"  |Delta2_set|={len(d2_set)}, |Delta2_4dist|={len(d2_4dist)}, |Delta2_indexed|={len(d2_idx)}, |Delta2_full|={d2_full}")
    # Combinatorial predictions for Sidon:
    nD = k*(k-1)//2
    print(f"  predicted: nD={nD}, nD*(nD-1)={nD*(nD-1)}, nD*C(k-2,2)={nD*(k-2)*(k-3)//2}, |D-D|={2*nD}, |D-D|^2-|D-D|={(2*nD)*(2*nD-1)}")
    return {
        'k': k,
        'N': N,
        'nDp': nDp,
        'Delta2_set': len(d2_set),
        'Delta2_4dist': len(d2_4dist),
        'Delta2_indexed': len(d2_idx),
        'Delta2_full': d2_full,
        'k4_upper': (k*(k-1)//2) ** 2,
    }


if __name__ == "__main__":
    print("=" * 80)
    print("Singer Sidon sets")
    print("=" * 80)
    singer_data = []
    for q in [3, 5, 7, 11, 13]:
        N, S = singer_set(q)
        d = report(f"Singer q={q}", S, N=N)
        d['q'] = q
        singer_data.append(d)

    print()
    print("=" * 80)
    print("Random Sidon sets at SAME (N, k) -- or smaller k if not findable")
    print("=" * 80)
    random.seed(42)
    random_data = []
    for q in [3, 5, 7, 11, 13]:
        N_target, S_singer = singer_set(q)
        k_target = len(S_singer)
        S_rand = None
        for attempt in range(10):
            S_rand = random_sidon(N_target, k_target, max_attempts=5000)
            if S_rand is not None and len(S_rand) == k_target:
                break
            S_rand = None
        if S_rand is None:
            # Try smaller k
            for k_try in range(k_target-1, k_target-4, -1):
                S_rand = random_sidon(N_target, k_try, max_attempts=10000)
                if S_rand is not None:
                    print(f"Random Sidon q={q}: settled for k={k_try}")
                    break
        if S_rand is None:
            print(f"Random Sidon q={q}: FAILED")
            continue
        assert verify_sidon(S_rand, N_target)
        d = report(f"Random Sidon q={q} (N={N_target},k={len(S_rand)})", S_rand, N=N_target)
        d['q'] = q
        random_data.append(d)

    print()
    print("=" * 80)
    print("Comparison Singer vs Random Sidon: EQUALITY check")
    print("=" * 80)
    # Index random_data by q
    rand_by_q = {d['q']: d for d in random_data if d is not None}
    print(f"{'q':>4} {'k_s':>4} {'k_r':>4} {'Delta2_set Singer':>20} {'Random':>10} {'EQ':>4}")
    for sd in singer_data:
        q = sd['q']
        if q not in rand_by_q:
            print(f"{q:>4} {sd['k']:>4} {'-':>4} {sd['Delta2_set']:>20} {'(no rand)':>10}")
            continue
        rd = rand_by_q[q]
        if sd['k'] == rd['k']:
            eq = '==' if sd['Delta2_set'] == rd['Delta2_set'] else '!='
        else:
            eq = '(k diff)'
        print(f"{q:>4} {sd['k']:>4} {rd['k']:>4} {sd['Delta2_set']:>20} {rd['Delta2_set']:>10} {eq:>4}")

    # Theorem check: are Delta2 quantities purely combinatorial?
    print()
    print("=" * 80)
    print("Combinatorial formula check")
    print("=" * 80)
    print(f"{'q':>4} {'k':>4} {'C(k,2)*(C(k,2)-1)':>20} {'Singer Delta2_set':>20} {'match':>6}")
    for sd in singer_data:
        k = sd['k']
        nD = k*(k-1)//2
        pred = nD * (nD - 1)
        match = '==' if pred == sd['Delta2_set'] else '!='
        print(f"{sd['q']:>4} {k:>4} {pred:>20} {sd['Delta2_set']:>20} {match:>6}")
