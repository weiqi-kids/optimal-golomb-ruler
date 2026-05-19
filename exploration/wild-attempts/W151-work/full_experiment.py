"""
W151 — Full experiment on Galois rigidity G(S) = |Aut(\widetilde\Delta_0(S))|

We test three candidate definitions of G(S), as the right notion is not a
priori unique:

(D1) "Multiplier group" — affine automorphisms a*S + b = S in Z_N (for cyclic
     S) or in Z (for integer S). This is the classical "multiplier group"
     of a difference set.

(D2) "Combinatorial graph aut" — permutations \sigma of the index set [k]
     such that d[\sigma(i)][\sigma(j)] = d[i][j] for all i,j. For Sidon S
     this is trivially {id} since all differences are distinct.

(D3) "Unoriented graph aut" — same as D2 but allowing d -> -d. Gives the
     reflection symmetry only when present.

We use (D1) as the operationally meaningful definition (it's what the W146
proposal of "Frobenius action on Singer" naturally corresponds to).

Question: does (D1) give a quantitative Singer-vs-non-Singer gap?
"""

from singer_robust import construct_singer
from itertools import permutations
import random
import math

def multiplier_group_cyclic(N, S):
    """{(a, b) \in Z_N \times Z_N : a*S + b == S as sets, a in (Z/N)^*}.
    Returns list of multipliers a (the b is determined uniquely up to
    translation, which we factor out by also fixing b)."""
    S_set = set(s % N for s in S)
    mults = []
    for a in range(1, N):
        if math.gcd(a, N) != 1:
            continue
        aS = set((a * s) % N for s in S)
        # need to find b s.t. aS + b = S
        # for any x0 in aS, b = (s_0 - x0) for some s_0 in S
        # if S + b' == S for some b', then S is centro-symmetric; otherwise
        # there's a unique b.
        x0 = min(aS)
        for s0 in S_set:
            b = (s0 - x0) % N
            shifted = set((y + b) % N for y in aS)
            if shifted == S_set:
                mults.append((a, b))
                break
    return mults

def multiplier_group_no_shift(N, S):
    """{a \in (Z/N)^* : a*S = S (as sets, no translation)}."""
    S_set = set(s % N for s in S)
    mults = []
    for a in range(N):
        if math.gcd(a, N) != 1 and a != 0:
            continue
        aS = set((a * s) % N for s in S)
        if aS == S_set:
            mults.append(a)
    return mults

def graph_aut_oriented(S, mod=None):
    """Permutations of [k] preserving difference matrix exactly."""
    k = len(S)
    if mod is None:
        d = [[S[i] - S[j] for j in range(k)] for i in range(k)]
    else:
        d = [[(S[i] - S[j]) % mod for j in range(k)] for i in range(k)]
    count = 0
    if k <= 8:
        for sig in permutations(range(k)):
            ok = True
            for i in range(k):
                if not ok: break
                for j in range(k):
                    if d[sig[i]][sig[j]] != d[i][j]:
                        ok = False; break
            if ok: count += 1
    else:
        # For Sidon, only id works for oriented
        # (verify by construction: if d[\sigma(i)][\sigma(j)]=d[i][j] for all (i,j),
        # then \sigma fixes each ordered pair (i,j), so \sigma = id.)
        count = 1
    return count

def graph_aut_reflection(S, mod=None):
    """Check if there's a global reflection symmetry: \sigma(i) = k-1-i?
    For integer S sorted, reflection means S + reverse(S) is constant, i.e.,
    s_i + s_{k-1-i} = const for all i. This is the centro-symmetric property.
    Returns 2 if symmetric, 1 otherwise (the oriented Aut size is 1; with
    sign-flip allowed we add the reflection.)
    """
    k = len(S)
    if mod is None:
        c = S[0] + S[-1]
        for i in range(k):
            if S[i] + S[k-1-i] != c:
                return 1
        return 2
    else:
        # For cyclic S, reflection x -> -x + b is in multiplier group
        # with a = -1 = N-1. We check separately.
        return None

def find_singer_multiplier_orbit(N, S, mults):
    """Verify Singer's multiplier 'q' is in the group. mults is the list
    from multiplier_group_cyclic.
    """
    mult_a = set(m[0] for m in mults)
    # Singer's Frobenius multiplier should be q (raising to qth power on
    # the difference set side). For N = q^2 + q + 1, q^3 = q^3 mod N.
    # Compute q^2 + q + 1 = N => q^3 - 1 = (q-1)*N => q^3 = 1 mod N* (q-1)
    # Actually we need q's order in (Z/N)^* to determine cycle structure.
    return mult_a

def random_sidon_in_ZN(N, k, max_trials=10000, seed=0):
    """Find a random Sidon subset of Z_N of size k by greedy random."""
    random.seed(seed)
    for trial in range(max_trials):
        avail = list(range(N))
        random.shuffle(avail)
        S = []
        diffs = set()
        for x in avail:
            ok = True
            new_diffs = set()
            for y in S:
                d1 = (x - y) % N
                d2 = (y - x) % N
                if d1 in diffs or d2 in diffs or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if ok:
                S.append(x)
                diffs |= new_diffs
                if len(S) == k:
                    return sorted(S)
    return None  # failed

def all_sidon_subsets_size_k_in_ZN(N, k, max_count=10**6):
    """Enumerate all Sidon subsets of Z_N of size k (up to translation).
    Uses backtracking. WARNING: exponential.
    """
    # Fix 0 as smallest element (translation-normalize)
    results = []
    def backtrack(S, last, diffs):
        if len(S) == k:
            results.append(tuple(S))
            return True
        if len(results) >= max_count:
            return False
        for x in range(last + 1, N):
            ok = True
            new_diffs = []
            for y in S:
                d1 = (x - y) % N
                d2 = (y - x) % N
                if d1 in diffs or d2 in diffs:
                    ok = False; break
                if d1 in new_diffs or d2 in new_diffs:
                    ok = False; break
                new_diffs.extend([d1, d2])
            if ok:
                S.append(x)
                diffs.update(new_diffs)
                if not backtrack(S, x, diffs):
                    return False
                S.pop()
                for d in new_diffs:
                    diffs.discard(d)
        return True
    backtrack([0], 0, set())
    return results


# ----------------------------------------------------------------------

def report_singer_mults():
    print("\n" + "=" * 72)
    print("Part 1: Singer multiplier groups")
    print("=" * 72)
    for q in [2, 3, 5, 7, 11, 13]:
        result = construct_singer(q)
        if result is None:
            print(f"q={q}: FAILED")
            continue
        N, S, _ = result
        mults = multiplier_group_cyclic(N, S)
        mults_a = [m[0] for m in mults]
        nshift = multiplier_group_no_shift(N, S)
        print(f"\nq={q}, N={N}={q}^2+{q}+1, |S|={q+1}={len(S)}")
        print(f"  S = {S}")
        print(f"  G(S) := |Multiplier group with translation| = {len(mults)}")
        print(f"  Multipliers a: {sorted(mults_a)}")
        print(f"  Fixed multipliers (a*S=S, no shift): {sorted(nshift)}")
        # Check Frobenius q in mults_a (or q*j for centered)
        if q in mults_a:
            print(f"  Frobenius q={q} is a multiplier ✓")
        else:
            print(f"  Frobenius q={q} NOT in raw multiplier list; checking q-power orbit...")
        # Powers of q mod N
        orbit_q = []
        x = 1
        for _ in range(N):
            orbit_q.append(x)
            x = (x * q) % N
            if x == 1: break
        orbit_q = [v % N for v in orbit_q]
        in_mult = [a in mults_a for a in orbit_q]
        print(f"  q-orbit mod N: {orbit_q}, all in mults: {all(in_mult)}")


def report_random_cyclic_mults():
    print("\n" + "=" * 72)
    print("Part 2: Random Sidon in Z_N — multiplier group distribution")
    print("=" * 72)
    cases = [(7, 3), (13, 4), (31, 6), (57, 8), (133, 12)]
    for (N, k) in cases:
        print(f"\nN={N}, k={k}:")
        mult_counts = []
        for seed in range(20):
            S = random_sidon_in_ZN(N, k, seed=seed)
            if S is None:
                continue
            mults = multiplier_group_cyclic(N, S)
            mult_counts.append(len(mults))
            if seed < 5:
                print(f"  seed={seed}: S={S[:8]}..., |M|={len(mults)}")
        from collections import Counter
        print(f"  Distribution of |M|: {Counter(mult_counts)}")


def report_all_sidon_at_N(N, k):
    """For small N, enumerate ALL Sidon subsets of size k in Z_N and analyze
    multiplier group distribution. Determines if Singer is unique with high G."""
    print(f"\n--- Enumerating all Sidon subsets of size {k} in Z_{N} ---")
    all_S = all_sidon_subsets_size_k_in_ZN(N, k, max_count=10**5)
    print(f"Found {len(all_S)} Sidon sets (with 0 fixed)")
    from collections import Counter
    g_values = []
    for S in all_S[:5000]:
        mults = multiplier_group_cyclic(N, list(S))
        g_values.append(len(mults))
    print(f"Distribution of G(S) = |M(S)| across first {len(g_values)} sets:")
    print(f"  {Counter(g_values)}")
    # Find sets with maximum G
    max_g = max(g_values) if g_values else 0
    high_g_sets = [(S, g) for S, g in zip(all_S, g_values) if g == max_g]
    print(f"Maximum G(S) = {max_g}, achieved by {len(high_g_sets)} sets")
    if high_g_sets:
        for S, g in high_g_sets[:5]:
            print(f"  {list(S)}")
    return g_values


if __name__ == "__main__":
    report_singer_mults()
    report_random_cyclic_mults()

    # Detailed analysis at small N
    print("\n" + "=" * 72)
    print("Part 3: Enumeration of all Sidon subsets in small Z_N")
    print("=" * 72)
    for (N, k) in [(7, 3), (13, 4), (21, 5), (31, 6), (57, 8)]:
        report_all_sidon_at_N(N, k)
