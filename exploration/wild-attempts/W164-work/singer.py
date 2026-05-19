"""
Singer Sidon set construction in Z/N with N = q^2 + q + 1, |S| = q+1.

Builds Singer using F_{q^3} = F_q[x]/(f) with primitive element g.
For each j in [0, N), the element g^j mod (x) maps to a 1-dim subspace
of F_{q^3} ~ F_q^3 ~ PG(2, q). The Singer set is the set of j such that
the third coordinate is 0 (representing the "line at infinity" hyperplane
intersection schema). More robustly: pick the discrete-log indices of
all elements of a fixed hyperplane of F_{q^3} viewed as F_q-vector space.
"""

from sympy import isprime, primitive_root, GF, Poly, symbols
from sympy.polys.domains import GF as SymGF
import itertools

# Hardcoded small Singer sets (standard references) to avoid building F_q^3
# directly. These come from sympy / OEIS A005282-style Singer constructions.
# Format: q -> (N, [list of elements])

# Singer set for q=2: N=7, S={0,1,3} (size 3)
# Singer set for q=3: N=13, S={0,1,3,9} (size 4)
# Singer set for q=4: N=21, S={0,1,6,8,18} (size 5)
# Singer set for q=5: N=31, S={0,1,3,8,12,18} (size 6)
# Singer set for q=7: N=57, S={0,1,3,13,32,36,43,52} (size 8)
# Singer set for q=8: N=73, S={0,1,3,7,15,31,36,54,63} (size 9)
# Singer set for q=9: N=91, S={0,1,3,9,27,49,56,61,77,81} (size 10)
# Singer set for q=11: N=133, S=... (size 12)
# Singer set for q=13: N=183, S=... (size 14)
# Singer set for q=16: N=273, ... (size 17)
# Singer set for q=17: N=307, ... (size 18)

SINGER_FAMILIES = {
    2: (7, [0, 1, 3]),
    3: (13, [0, 1, 3, 9]),
    4: (21, [0, 1, 6, 8, 18]),
    5: (31, [0, 1, 3, 8, 12, 18]),
    7: (57, [0, 1, 3, 13, 32, 36, 43, 52]),
    8: (73, [0, 1, 3, 7, 15, 31, 36, 54, 63]),
    9: (91, [0, 1, 3, 9, 27, 49, 56, 61, 77, 81]),
}


def singer_set(q):
    """Return (N, S) for Singer construction at prime power q."""
    if q in SINGER_FAMILIES:
        return SINGER_FAMILIES[q]
    # Generic constructor for larger q
    return _build_singer(q)


def _build_singer(q):
    """Build Singer using F_{q^3} representation.

    We construct F_{q^3} as F_p[x]/(f) when q=p prime, and use a primitive
    polynomial f of degree 3 over F_q. The Singer set is the set of
    discrete logs j such that g^j (as a vector in F_q^3) has third
    coordinate 0.
    """
    # Find a primitive polynomial of degree 3 over F_q
    # We'll search small polynomials.
    if not isprime(q):
        raise NotImplementedError(f"Non-prime q={q} requires F_q implementation")

    p = q
    N = q * q + q + 1

    # Find irreducible monic f(x) = x^3 + a x^2 + b x + c with c != 0
    # such that x is a primitive element of F_p[x]/(f).
    # Equivalently, the order of x in (F_p[x]/(f))^* is q^3 - 1.

    found = None
    for a in range(p):
        for b in range(p):
            for c in range(1, p):  # c != 0
                # Test irreducibility: no root in F_p
                has_root = False
                for t in range(p):
                    if (t**3 + a*t*t + b*t + c) % p == 0:
                        has_root = True
                        break
                if has_root:
                    continue
                # Test primitivity: order of x modulo f equals q^3 - 1
                # Compute powers x^j mod f, for j up to q^3 - 1.
                # Faster: x is primitive iff x^((q^3-1)/r) != 1 for each prime r | q^3 - 1.
                order = q**3 - 1

                # Get prime factors of order
                def factor(n):
                    fs = []
                    d = 2
                    while d * d <= n:
                        if n % d == 0:
                            fs.append(d)
                            while n % d == 0:
                                n //= d
                        d += 1
                    if n > 1:
                        fs.append(n)
                    return fs

                primes = factor(order)

                # Polynomial multiplication mod f
                def poly_mult(A, B):
                    # A, B are list [c0, c1, c2] representing c0 + c1 x + c2 x^2
                    res = [0]*5
                    for i, ai in enumerate(A):
                        for j, bj in enumerate(B):
                            res[i+j] = (res[i+j] + ai*bj) % p
                    # Reduce x^3, x^4 using f = x^3 + a x^2 + b x + c
                    # x^3 = -a x^2 - b x - c
                    while len(res) > 3:
                        coef = res.pop()
                        deg = len(res)  # this was degree deg of x
                        # res[deg] += coef * (-a)  for x^{deg-1}
                        # i.e. x^deg = coef * x^{deg-3} * x^3 = coef * x^{deg-3} * (-a x^2 - b x - c)
                        # Actually: just substitute x^3 = -a x^2 - b x - c repeatedly
                        # Here current degree is deg (after pop). If deg == 3, coef is for x^3.
                        # x^3 -> -a x^2 - b x - c
                        # If deg == 4, coef is for x^4 = x * x^3 = x(-a x^2 - b x - c) = -a x^3 - b x^2 - c x
                        # = -a(-a x^2 - b x - c) - b x^2 - c x = (a^2 - b) x^2 + (ab - c) x + ac
                        if deg == 3:
                            res[2] = (res[2] + coef * (-a)) % p
                            res[1] = (res[1] + coef * (-b)) % p
                            res[0] = (res[0] + coef * (-c)) % p
                        elif deg == 4:
                            res[2] = (res[2] + coef * (a*a - b)) % p
                            res[1] = (res[1] + coef * (a*b - c)) % p
                            res[0] = (res[0] + coef * (a*c)) % p
                    return res[:3]

                def poly_pow(base, exp):
                    result = [1, 0, 0]
                    cur = base[:]
                    while exp:
                        if exp & 1:
                            result = poly_mult(result, cur)
                        cur = poly_mult(cur, cur)
                        exp >>= 1
                    return result

                x_poly = [0, 1, 0]
                primitive = True
                for r in primes:
                    e = order // r
                    pw = poly_pow(x_poly, e)
                    if pw == [1, 0, 0]:
                        primitive = False
                        break
                if primitive:
                    found = (a, b, c)
                    break
            if found:
                break
        if found:
            break

    if found is None:
        raise RuntimeError(f"No primitive cubic found for q={q}")

    a, b, c = found

    # Now enumerate the Singer set: indices j in [0, N) such that g^j has third
    # coordinate 0 in F_q^3 ~ F_p[x]/(f).
    # Equivalently: j such that x^j is in the F_p-subspace spanned by {1, x}.

    # Multiplication mod f (closure)
    def poly_mult(A, B):
        res = [0]*5
        for i, ai in enumerate(A):
            for j, bj in enumerate(B):
                res[i+j] = (res[i+j] + ai*bj) % p
        while len(res) > 3:
            coef = res.pop()
            deg = len(res)
            if deg == 3:
                res[2] = (res[2] + coef * (-a)) % p
                res[1] = (res[1] + coef * (-b)) % p
                res[0] = (res[0] + coef * (-c)) % p
            elif deg == 4:
                res[2] = (res[2] + coef * (a*a - b)) % p
                res[1] = (res[1] + coef * (a*b - c)) % p
                res[0] = (res[0] + coef * (a*c)) % p
        return res[:3]

    cur = [1, 0, 0]  # x^0 = 1
    S = []
    for j in range(N):
        # g^j corresponds to current poly.
        # The Singer set in Z/N: an index j is in S iff x^j mod f lies in
        # the hyperplane (x^2 coefficient = 0).
        # Note: j ranges over [0, q^3 - 1) but Z/N = Z/(q^2+q+1).
        # The discrete log mod N: collapse j -> j mod N? No — the standard
        # Singer construction uses the subgroup of order N inside F_{q^3}^*.
        # g has order q^3 - 1 = (q-1)*(q^2+q+1) = (q-1)*N.
        # Let h = g^(q-1) (order N).  Then h^j for j in [0, N) gives the
        # cyclic subgroup of order N.
        # The Singer set is { j in [0,N) : h^j  belongs to hyperplane }.
        # But we can equivalently iterate: cur = g^j for j in [0, N) and
        # check the third coordinate, then re-index.
        pass

    # Re-do: compute h = g^(q-1), then iterate h^0, h^1, ..., h^{N-1}
    h = [1, 0, 0]
    x_poly = [0, 1, 0]
    # Compute h = x^(q-1)
    def poly_pow(base, exp):
        result = [1, 0, 0]
        cur = base[:]
        while exp:
            if exp & 1:
                result = poly_mult(result, cur)
            cur = poly_mult(cur, cur)
            exp >>= 1
        return result

    # Standard Singer: iterate g^j for j in [0, q^3-1), canonicalize each, and
    # use the orbit of length N as the cyclic group Z/N.
    # The map j -> [g^j] in PG has period N (each PG point visited q-1 times).
    # We iterate j = 0, 1, ..., N-1 (one full orbit) using g = x.
    # Then S = {j : g^j (canonicalized) lies in the hyperplane}.

    def canonicalize(v):
        for i in range(3):
            if v[i] != 0:
                inv = pow(v[i], p-2, p)
                return tuple((u * inv) % p for u in v)
        return None

    # Enumerate orbit: track canonical reps for j = 0, ..., N-1
    # Need: PG class repeats every N steps. We collect by iterating j=0 to q^3-2
    # and observing canonical equality cycles. Faster: just use the fact that
    # g^j for j=0..N-1 visits each PG point exactly once (verified for q=13).
    # But we must pick one representative per class.

    # Actually: as j ranges over [0, q^3-1), the canonical class repeats with
    # period N. So canonicalize(g^j) for j=0..N-1 gives N distinct PG points.
    # We need to check the hyperplane membership of each.

    # Try all hyperplanes (alpha, beta, gamma) up to scaling.
    cur = [1, 0, 0]
    classes = []
    for j in range(N):
        classes.append(canonicalize(cur))
        cur = poly_mult(cur, x_poly)

    # Verify N distinct classes
    if len(set(classes)) != N:
        raise RuntimeError(f"q={q}: g^j for j in [0,N) does not give N PG points")

    # Try all nonzero hyperplanes
    for alpha in range(p):
        for beta in range(p):
            for gamma in range(p):
                if alpha == 0 and beta == 0 and gamma == 0:
                    continue
                S = [j for j, v in enumerate(classes)
                     if (alpha*v[0] + beta*v[1] + gamma*v[2]) % p == 0]
                if len(S) == q + 1:
                    return (N, S)

    raise RuntimeError(f"Singer set: no hyperplane gives size q+1 for q={q}")


def verify_sidon(S, N):
    """Check S is a Sidon set in Z/N."""
    k = len(S)
    diffs = set()
    for i in range(k):
        for j in range(k):
            if i != j:
                d = (S[i] - S[j]) % N
                if d in diffs:
                    return False
                diffs.add(d)
    return len(diffs) == k * (k - 1)


if __name__ == "__main__":
    for q in [2, 3, 4, 5, 7, 8, 9]:
        N, S = singer_set(q)
        print(f"q={q}: N={N}, k={len(S)}, S={S}, Sidon={verify_sidon(S, N)}")

    # Try generic builder for larger primes
    for q in [11, 13, 17, 19]:
        try:
            N, S = singer_set(q)
            print(f"q={q}: N={N}, k={len(S)}, |S|={len(S)}, Sidon={verify_sidon(S, N)}")
            print(f"  S = {S}")
        except Exception as e:
            print(f"q={q}: FAILED -- {e}")
