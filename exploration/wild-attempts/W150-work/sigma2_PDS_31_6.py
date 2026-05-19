"""W150 §3.2. Check sigma_2 on the 5 PDS classes at (N, k) = (31, 6).

These are CYCLIC Sidon sets where every nonzero d mod 31 appears exactly once
as a difference. Per W149 §3.2, they have identical variance but distinct
higher local-count moments.

Question: Do the 5 share sigma_2 under various readings?
"""
import itertools
from collections import Counter
from sigma2_collapse import (
    is_sidon_cyc, sigma2_R1_cyclic, sigma2_R2_cyclic,
    canon_trans_refl, all_sidon_cyclic,
)


def sigma2_R4_cyclic(S, N):
    """Reading R4: cumulative 3-point pattern frequencies.

    For each unordered pair {d1, d2} of nonzero elements of Z/N, count the number
    of 3-paths (s1, s2, s3) in S with {s1-s2, s2-s3} = {d1, d2}. (Order-symmetric.)
    Partition by multiplicities."""
    counts = Counter()
    for a, b, c in itertools.permutations(S, 3):
        d1, d2 = (a - b) % N, (b - c) % N
        # unordered pair
        key = tuple(sorted([d1, d2]))
        counts[key] += 1
    return tuple(sorted(counts.values(), reverse=True))


def sigma2_R5_cyclic(S, N):
    """Reading R5: the 'B_2 spectrum' — for each d in Z/N, count r_S^{(2)}(d) =
    #{(s1, s2) in S^2 : s1 + s2 ≡ d}. (Sumset multiplicities.)
    For Sidon, r_S^{(2)}(d) in {0, 1} or {0, 2} (with the 2 from order). So partition
    is uninteresting. But we can also do r_S^{(2)}(d) = #{(s1, s2): s1 + s2 = d, s1 < s2}."""
    counts = Counter()
    for a, b in itertools.combinations(S, 2):
        counts[(a + b) % N] += 1
    return tuple(sorted(counts.values(), reverse=True))


def sigma2_R6_cyclic(S, N):
    """Reading R6: the 'representation function r_S * r_S' / autocorrelation.

    For each d in Z/N, count #{(s1,s2,s3,s4) in S^4 : s1 - s2 + s3 - s4 ≡ d}.
    By Sidon (s1,s2,s3,s4) with s1-s2+s3-s4 = 0 has only trivial solutions
    (s1=s2, s3=s4 or s1=s4, s2=s3) — total k^2 + k(k-1).
    For d != 0, the count is the autoconvolution of r_S(.) — gives finer info."""
    # r_S(d) = #{(s1, s2) : s1 - s2 = d}
    r = Counter()
    for s1, s2 in itertools.product(S, repeat=2):
        r[(s1 - s2) % N] += 1
    # Now autoconvolve: r * r (d) = sum_e r(e) r(d - e)
    rr = Counter()
    for e in r:
        for f in r:
            rr[(e + f) % N] += r[e] * r[f]
    return tuple(sorted(rr.values(), reverse=True))


def sigma2_R7_cyclic(S, N):
    """Reading R7: TRIPLE correlation a_S(d1, d2) = #{x in S : x, x+d1, x+d2 in S}.

    This is the natural 'second-level' object. Partition by multiplicities of a_S(.,.)
    over (d1, d2) in (Z/N\\{0})^2."""
    Sset = set(s % N for s in S)
    counts = Counter()
    for d1, d2 in itertools.product(range(1, N), repeat=2):
        if d1 == d2: continue  # path requires distinct intermediate; for x, x+d1, x+d2 distinct we need d1 != d2, d1 != 0, d2 != 0
        a = sum(1 for x in range(N) if x in Sset and (x + d1) % N in Sset and (x + d2) % N in Sset)
        counts[(d1, d2)] = a
    return tuple(sorted(counts.values(), reverse=True))


def list_31_6_PDS():
    """The 5 classes at (31, 6), per W149 §3.2."""
    return [
        ("A_Singer_q5", (0, 1, 3, 8, 12, 18)),
        ("B", (0, 1, 3, 10, 14, 26)),
        ("C", (0, 1, 4, 6, 13, 21)),
        ("D", (0, 1, 4, 10, 12, 17)),
        ("E", (0, 1, 8, 11, 13, 17)),
    ]


def main():
    N = 31
    classes = list_31_6_PDS()
    # Verify each is Sidon mod 31 and is a PDS (every nonzero diff once)
    for name, S in classes:
        ok = is_sidon_cyc(S, N)
        diffs = sorted((a - b) % N for a, b in itertools.permutations(S, 2))
        assert len(set(diffs)) == 30, f"{name} not PDS: {len(set(diffs))} distinct diffs"
        assert all(diffs.count(d) == 1 for d in range(1, N))
        print(f"{name}: S={S}, Sidon={ok}, PDS confirmed")

    print()
    for reading, fn in [
        ("R1 (path-tuple histogram)", lambda S: sigma2_R1_cyclic(S, N)),
        ("R2 (autoconvolution Delta*Delta)", lambda S: sigma2_R2_cyclic(S, N)),
        ("R4 (unordered path-tuple)", lambda S: sigma2_R4_cyclic(S, N)),
        ("R5 (sumset r_S^{(2)})", lambda S: sigma2_R5_cyclic(S, N)),
        ("R6 (autocorrelation r*r)", lambda S: sigma2_R6_cyclic(S, N)),
        ("R7 (triple correlation a_S(d1,d2))", lambda S: sigma2_R7_cyclic(S, N)),
    ]:
        print(f"\n--- Reading {reading} ---")
        for name, S in classes:
            sig = fn(S)
            # truncate for display
            sig_short = sig if len(repr(sig)) < 200 else (sig[:8] + (f" ...[total {len(sig)}]",))
            print(f"  {name}: {sig_short}")
        # Are they all equal?
        sigs = [fn(S) for _, S in classes]
        print(f"  All equal? {len(set(sigs)) == 1}, distinct count: {len(set(sigs))}")


if __name__ == "__main__":
    main()
