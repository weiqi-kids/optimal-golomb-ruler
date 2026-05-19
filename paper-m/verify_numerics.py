"""
Verification script for the numerical values appearing in
Theorem 3.1, Lemma 3.3 proof, and Table 5.1 of paper.tex.

Run: python3 verify_numerics.py
"""
from fractions import Fraction

# ---- Theorem 3.1: Bloom-Golomb pair ----
A = [0, 1, 5, 7, 15, 18]
B = [0, 1, 3, 8, 14, 18]


def mean(S):
    return Fraction(sum(S), len(S))


def gap_moment(S, p):
    return sum((S[i + 1] - S[i]) ** p for i in range(len(S) - 1))


def central_moment(S, r):
    m = mean(S)
    return sum((Fraction(s) - m) ** r for s in S)


print("=" * 60)
print("Theorem 3.1 verification")
print("=" * 60)
for label, S in [("A", A), ("B", B)]:
    print(f"\n{label} = {S}")
    print(f"  sum = {sum(S)}, mean = {mean(S)}")
    print(f"  M_2 (gap moment) = {gap_moment(S, 2)}")
    for r in [2, 4, 6, 8]:
        m = central_moment(S, r)
        print(f"  m_{r} = {m} = {float(m):.6f}")

# Differences
print("\nDifference multisets equal?", end=" ")
def diffs(S):
    return sorted([abs(a - b) for a in S for b in S if a != b])
print(diffs(A) == diffs(B))

# ---- Lemma 3.3 proof: p_3 centered ----
print("\n" + "=" * 60)
print("Lemma 3.3 proof: p_3 centered values")
print("=" * 60)
for label, S in [("A", A), ("B", B)]:
    m = mean(S)
    Sc = [Fraction(s) - m for s in S]
    p3 = sum(s ** 3 for s in Sc)
    print(f"  p_3({label}') = {p3}")

# ---- Table 5.1: Bose-Chowla M_2 ----
print("\n" + "=" * 60)
print("Table 5.1: Bose-Chowla canonical lifts")
print("=" * 60)


def least_nonresidue(p):
    """Find the least r >= 2 such that r is a QNR mod p."""
    for r in range(2, p):
        # Check if r is a QR
        is_qr = False
        for x in range(p):
            if (x * x) % p == r % p:
                is_qr = True
                break
        if not is_qr:
            return r
    raise ValueError(f"No QNR found for p = {p}")


def multiply_fp2(a, b, r, p):
    """Multiply two elements (a0, a1), (b0, b1) of F_p[x]/(x^2 - r)."""
    a0, a1 = a
    b0, b1 = b
    c0 = (a0 * b0 + a1 * b1 * r) % p
    c1 = (a0 * b1 + a1 * b0) % p
    return (c0, c1)


def order_fp2(g, r, p):
    """Compute multiplicative order of g in F_{p^2}^*."""
    one = (1, 0)
    cur = g
    n = 1
    target = p * p - 1
    while cur != one:
        cur = multiply_fp2(cur, g, r, p)
        n += 1
        if n > target:
            return -1
    return n


def find_primitive_root(p, r):
    """Find the lexicographically smallest primitive root of F_p[x]/(x^2 - r).
    Lex order: (a, b) with a-coordinate first."""
    target = p * p - 1
    for a in range(p):
        for b in range(p):
            if (a, b) == (0, 0):
                continue
            if order_fp2((a, b), r, p) == target:
                return (a, b)
    raise ValueError(f"No primitive root for p={p}")


def discrete_log_table(theta, r, p):
    """Build log_theta table: dict mapping (a, b) -> log."""
    table = {}
    cur = (1, 0)
    for k in range(p * p - 1):
        table[cur] = k
        cur = multiply_fp2(cur, theta, r, p)
    return table


def bose_chowla(p):
    r = least_nonresidue(p)
    theta = find_primitive_root(p, r)
    log_table = discrete_log_table(theta, r, p)
    # S = { log_theta(x + a) : a in F_p } where x = (0, 1)
    S = []
    for a in range(p):
        elt = (a, 1)  # = a + 1*x in F_p[x]/(x^2 - r)
        S.append(log_table[elt])
    return sorted(S)


def verify_sidon(S, modulus):
    """Check that S is Sidon mod `modulus`."""
    seen = set()
    for i, a in enumerate(S):
        for j, b in enumerate(S):
            if i == j:
                continue
            d = (a - b) % modulus
            if d in seen:
                return False
            seen.add(d)
    return True


primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
print(f"{'p':>3} {'k':>3} {'N':>6} {'M_2':>12} {'M_2/N^1.5':>12} {'M_2(k-1)/sig^2':>16}")
for p in primes:
    S = bose_chowla(p)
    N = p * p - 1
    assert verify_sidon(S, N), f"Sidon check failed for p={p}"
    k = len(S)
    sigma = S[-1] - S[0]
    M2 = sum((S[i + 1] - S[i]) ** 2 for i in range(k - 1))
    ratio_N = float(M2) / (N ** 1.5)
    saturation = float(M2) * (k - 1) / (sigma * sigma) if sigma > 0 else 0
    print(f"{p:>3} {k:>3} {N:>6} {M2:>12} {ratio_N:>12.3f} {saturation:>16.3f}")
