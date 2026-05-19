"""
W150 §3. Verify that sigma_2 (as histogram-of-multiplicities) is CONSTANT on Sidon sets
of size k, under multiple reasonable readings.

Readings tested:
  (R1) sigma_2 = (partition of multiplicities of Delta^(1)_*(S),
                  partition of multiplicities of {(s1-s2, s2-s3) : 3-paths})
  (R2) sigma_2 = (partition of mult of Delta(S),
                  partition of mult of Delta * Delta on Z/N (convolution counts))
  (R3) sigma_2 = (partition of mult of Delta(S),
                  partition of mult on (Z/N)^2 of 3-path-difference-pairs)

Run on:
  - all Sidon sets in [N], k = floor(sqrt(N)) ± 1, small N
  - 5 PDS classes at (31, 6)
  - All Sidon size 5 sets in [21]
"""
import itertools
from collections import Counter


def is_sidon_int(S):
    diffs = set()
    for a, b in itertools.combinations(S, 2):
        d = abs(a - b)
        if d in diffs: return False
        diffs.add(d)
    return True


def is_sidon_cyc(S, N):
    diffs = set()
    for a, b in itertools.permutations(S, 2):
        d = (a - b) % N
        if d == 0: return False
        if d in diffs: return False
        diffs.add(d)
    return True


def all_sidon_sets_int(N, k):
    """All Sidon subsets of [0, N) of size k, with 0 ∈ S, canonicalized by min=0."""
    out = []
    for combo in itertools.combinations(range(1, N), k - 1):
        S = (0,) + combo
        if is_sidon_int(S):
            out.append(S)
    return out


def all_sidon_cyclic(N, k):
    out = []
    for combo in itertools.combinations(range(1, N), k - 1):
        S = (0,) + combo
        if is_sidon_cyc(S, N):
            out.append(S)
    return out


def canon_trans_refl(S, N):
    """Canonical form under translation + reflection in Z/N."""
    options = []
    Sset = set(S)
    for t in range(N):
        R = tuple(sorted((s + t) % N for s in Sset))
        options.append(R)
        Rrev = tuple(sorted((-s + t) % N for s in Sset))
        options.append(Rrev)
    return min(options)


def canon_trans_refl_int(S):
    """Canonical form under translation + reflection in Z."""
    a = min(S)
    b = max(S)
    S0 = tuple(sorted(s - a for s in S))
    S1 = tuple(sorted(b - a - s for s in S))[::-1]
    S1 = tuple(sorted(b - a - s for s in S))
    return min(S0, S1)


# --- Reading R1 ---
def sigma2_R1(S):
    d1 = Counter(a - b for a, b in itertools.permutations(S, 2))
    d2 = Counter((a - b, b - c) for a, b, c in itertools.permutations(S, 3))
    return (tuple(sorted(d1.values(), reverse=True)),
            tuple(sorted(d2.values(), reverse=True)))


def sigma2_R1_cyclic(S, N):
    d1 = Counter((a - b) % N for a, b in itertools.permutations(S, 2))
    d2 = Counter(((a - b) % N, (b - c) % N) for a, b, c in itertools.permutations(S, 3))
    return (tuple(sorted(d1.values(), reverse=True)),
            tuple(sorted(d2.values(), reverse=True)))


# --- Reading R2: level-2 via Delta * Delta convolution on Z/N ---
def sigma2_R2_cyclic(S, N):
    """Level-1: standard. Level-2: multiplicities of (a + b) mod N for a,b in Delta(S)
    (excluding identical pair to avoid trivial 0)."""
    deltas = [(a - b) % N for a, b in itertools.permutations(S, 2)]
    d1 = Counter(deltas)
    # autoconvolution: sum of two diffs
    d2_vals = []
    for a in deltas:
        for b in deltas:
            d2_vals.append((a + b) % N)
    d2 = Counter(d2_vals)
    return (tuple(sorted(d1.values(), reverse=True)),
            tuple(sorted(d2.values(), reverse=True)))


# --- Reading R3: same as R1 but cyclic ---
# (covered by sigma2_R1_cyclic)


def report_for_params(N, k):
    print(f"\n=== N={N}, k={k} ===")
    # Linear Sidon sets in [0, N), with 0 included
    sets_int = all_sidon_sets_int(N, k)
    # Canonicalize under translation + reflection in Z
    seen = set()
    reps_int = []
    for S in sets_int:
        c = canon_trans_refl_int(S)
        if c not in seen:
            seen.add(c)
            reps_int.append(c)
    print(f"  Linear Sidon classes (up to translation/reflection in Z, with 0 ∈ S): {len(reps_int)}")

    # Group by sigma_2 (R1)
    classes_r1 = Counter()
    for S in reps_int:
        sig = sigma2_R1(S)
        classes_r1[sig] += 1
    print(f"  sigma_2 (R1, linear) distinct values: {len(classes_r1)}")
    print(f"  Class size distribution (R1): {sorted(classes_r1.values(), reverse=True)[:10]}")

    # Cyclic
    sets_cyc = all_sidon_cyclic(N, k)
    seen_c = set()
    reps_cyc = []
    for S in sets_cyc:
        c = canon_trans_refl(S, N)
        if c not in seen_c:
            seen_c.add(c)
            reps_cyc.append(c)
    print(f"  Cyclic Sidon classes (up to translation/reflection in Z/N): {len(reps_cyc)}")

    classes_r1c = Counter()
    classes_r2c = Counter()
    for S in reps_cyc:
        classes_r1c[sigma2_R1_cyclic(S, N)] += 1
        classes_r2c[sigma2_R2_cyclic(S, N)] += 1
    print(f"  sigma_2 (R1, cyclic) distinct: {len(classes_r1c)}, sizes: {sorted(classes_r1c.values(), reverse=True)[:10]}")
    print(f"  sigma_2 (R2, cyclic) distinct: {len(classes_r2c)}, sizes: {sorted(classes_r2c.values(), reverse=True)[:10]}")


if __name__ == "__main__":
    # Small Sidon at perfect-difference-set parameters
    for (N, k) in [(7, 3), (13, 4), (21, 5), (31, 6)]:
        report_for_params(N, k)

    # Slightly sub-Lindström
    print("\n\n--- Sub-Lindström-ish ---")
    for (N, k) in [(20, 5), (25, 5), (30, 6), (35, 6), (40, 7), (50, 7)]:
        report_for_params(N, k)
