"""Deeper investigation: variance of local count defect for Singer vs Sidon-extremal.

Key question: Does the local-count distribution distinguish Singer from generic
Sidon, in a way NOT captured by Delta(S)?

First fact: Delta(S) determines |S| and N (via 1 + |Delta(S)|/2 for symmetric,
or by counting). So local counts in arithmetic progressions / intervals depend
ONLY on S, not on Delta(S) directly — different S with same Delta(S) (translates)
have identical defect distributions modulo translation. But up to translation,
local count distribution is determined by S/translation.

Crucial question: is local-count distribution function of Delta(S)?
  S = {0, 1, 3} mod 7 (Singer q=2)
  S' = translate or reflect — same defect distribution.
  Are there non-Singer Sidon sets of size 3 in Z/7? Total |S|=3 in Z/7 with
  Sidon: need 6 distinct nonzero differences. Z/7 has 6 nonzero elements,
  so any Sidon S of size 3 in Z/7 must be a perfect difference set.
  Hence the comparison fails at q=2.

Move to: Sidon sets of size k in Z_N where Singer doesn't exist (N != q^2+q+1)
OR where k < q+1 (sub-Singer).

Test: B_2[1] sequences in [N] (subsets of Z), compare to Singer modular.

Goal: find pair (S, S') of Sidon sets in [N] with |S|=|S'| and DIFFERENT
local-count variances. This shows local-count distribution is NOT determined
by Delta(S).
"""
import itertools, random
from collections import Counter
import statistics

def is_sidon(S):
    diffs = set()
    for a, b in itertools.combinations(S, 2):
        d = a - b
        if d in diffs or -d in diffs: return False
        diffs.add(d); diffs.add(-d)
    return True

def all_sidon_sets(N, k, limit=2000):
    """Enumerate Sidon sets of size k in [0, N-1] (containing 0)."""
    out = []
    for combo in itertools.combinations(range(1, N), k-1):
        S = (0,) + combo
        if is_sidon(S):
            out.append(S)
            if len(out) >= limit: break
    return out

def interval_local_count(S, N, L):
    """All length-L cyclic intervals in Z/N."""
    Sset = set(s % N for s in S)
    counts = []
    for a in range(N):
        c = sum(1 for j in range(L) if (a+j) % N in Sset)
        counts.append(c)
    return counts

def variance(xs):
    return statistics.pvariance(xs) if len(xs) > 1 else 0.0

def main():
    # B_2[1] in [N] for small N
    # We embed S in Z/M for some M, then compute local counts.
    print("=== Sidon sets in [0, N-1]: variance of local count over Z/N cyclic ===")
    for N in [13, 17, 21, 25, 31]:
        for k in [4, 5, 6]:
            sets = all_sidon_sets(N, k, limit=500)
            # for each, compute variance at L=N/3
            L = max(2, N // 3)
            data = []
            for S in sets:
                counts = interval_local_count(S, N, L)
                v = variance(counts)
                # also: support size of count distribution
                support = len(set(counts))
                # also: T_2 / energy
                # energy E_2(S, N) = sum over r in Z/N of r_S(r)^2 where r_S = chi_S * chi_S
                Sset = set(S)
                rep = Counter()
                for a, b in itertools.permutations(Sset, 2):
                    rep[(a-b) % N] += 1
                # Sidon implies rep[d] <= 1, so energy = k(k-1)
                E2 = sum(v*v for v in rep.values()) + k  # add r(0) = k
                data.append((v, support, E2, S))
            if not data: continue
            # find min and max variance
            data.sort()
            vmin, smin, e2min, Smin = data[0]
            vmax, smax, e2max, Smax = data[-1]
            print(f"  N={N}, k={k}, L={L}: #sets={len(data)}, var range [{vmin:.4f}, {vmax:.4f}]")
            if len(data) > 0 and vmax > vmin + 1e-6:
                print(f"    min-var set: {Smin}, support={smin}, E2={e2min}")
                print(f"    max-var set: {Smax}, support={smax}, E2={e2max}")

    # Key test: do Sidon sets with same Delta differ in local count variance?
    # Delta(S) is determined up to reflection by S (for Sidon, Delta = {±(s-t)}).
    # Sets with same multiset of differences are "homometric": rare but exist.
    # For Sidon sets, homometric pairs: S and -S (reflection) have same Delta.
    # These give same variance (cyclic symmetry).
    # So restricted to S/translation/reflection, local count variance is a
    # function of S itself.

    # But within translation equivalence class: trivially function of Delta
    # AND of position. The question: does varying S with same Delta (up to
    # translation/reflection) — is there freedom?
    # For B_2[1], the only homometric pairs are S and -S typically.

    # So local-count distribution gives strictly finer info than Delta(S)
    # modulo {±, translation}? Let's check.

    # Test: enumerate Sidon sets of size 5 in Z/13 (modular). Group by Delta.
    print("\n=== Group by Delta(S) (modular) ===")
    from collections import defaultdict
    for N in [13, 21, 25]:
        sets = all_sidon_sets(N, 5, limit=2000)
        # compute delta multiset
        groups = defaultdict(list)
        for S in sets:
            d = tuple(sorted((a-b) % N for a,b in itertools.permutations(S,2)))
            groups[d].append(S)
        # group sizes
        nontrivial = {k: v for k,v in groups.items() if len(v) > 1}
        print(f"  N={N}: {len(groups)} delta-classes, "
              f"largest = {max(len(v) for v in groups.values())}, "
              f"non-singleton classes = {len(nontrivial)}")

if __name__ == "__main__":
    main()
