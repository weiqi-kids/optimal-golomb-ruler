"""
Singer difference set construction for prime powers q.
Singer set S has q+1 elements in Z/(q^2+q+1)Z with all pairwise differences distinct mod (q^2+q+1).
Lifting to integers in [1, q^2+q+1] gives a Sidon set of size q+1 with max element <= q^2+q+1.

Then N = q^2 + q + 1 (or slightly larger after shifts), and |S| = q+1.
Lindstrom bound: sqrt(N) + N^{1/4} + 1.
At N = q^2+q+1: sqrt(N) ~ q + 0.5, so bound ~ q + 0.5 + q^{1/2} + 1.
Singer gives q+1, which is below the bound by ~q^{1/2}. So Singer alone won't refute.
But we want to AUGMENT Singer by adding a few extra elements, hoping to exceed bound.
"""

import sys
import random
from sympy import isprime, primerange

def is_prime_power(n):
    if n < 2: return None
    for p in primerange(2, int(n**0.5)+2):
        if n % p == 0:
            m = n
            while m % p == 0:
                m //= p
            if m == 1:
                # n = p^k
                k = 0
                m2 = n
                while m2 > 1:
                    m2 //= p
                    k += 1
                return (p, k)
            return None
    # n itself prime
    return (n, 1)

def singer_set_prime(q):
    """Construct Singer set for prime q (GF(q) only, k=1 case via cyclic difference sets).
    Returns sorted list of q+1 integers in [0, q^2+q].
    Uses the standard construction: representatives of 1-dim subspaces of GF(q^3) under
    multiplication by a primitive element. For prime q, we work in GF(q^3) = GF(q)[x]/(f)
    where f is an irreducible cubic.
    """
    # Find irreducible monic cubic f(x) = x^3 + a x^2 + b x + c over GF(q)
    # An element is irreducible iff it has no roots in GF(q) AND no factor of degree 1 or 2
    # For cubic over GF(q): irreducible iff has no roots in GF(q) AND has no roots in GF(q^2) other than via Frobenius.
    # Simpler: enumerate cubics, check that gcd(x^q - x, f) = 1 (no GF(q) roots)
    # and gcd(x^{q^2} - x, f) = 1 (no GF(q^2) roots beyond GF(q))
    # but if no GF(q) roots and degree 3, then irreducible only if no degree-1 factor.
    # Actually for cubic over GF(q): reducible iff has root in GF(q).
    # Because if reducible degree 3 = 1+2 or 1+1+1, both have a linear factor.
    # 1+2 means linear factor exists. So: cubic over GF(q) is irreducible iff no root in GF(q).

    # Search for irreducible cubic
    def has_root_modq(coeffs, q):
        # f(x) = x^3 + a x^2 + b x + c
        a, b, c = coeffs
        for x in range(q):
            v = (pow(x, 3, q) + a*x*x + b*x + c) % q
            if v == 0:
                return True
        return False

    irr = None
    for a in range(q):
        for b in range(q):
            for c in range(1, q):  # c != 0 typically
                if not has_root_modq((a,b,c), q):
                    irr = (a, b, c)
                    break
            if irr: break
        if irr: break
    if irr is None:
        raise RuntimeError(f"No irreducible cubic over GF({q})")

    a_coef, b_coef, c_coef = irr
    # GF(q^3) elements as polynomials of degree < 3, coeffs in GF(q).
    # Represent as tuple (e0, e1, e2) meaning e0 + e1*x + e2*x^2.
    # Multiplication: (e0+e1*x+e2*x^2) * (f0+f1*x+f2*x^2) mod (x^3 + a x^2 + b x + c)
    # Note: x^3 = -a*x^2 - b*x - c (mod f).

    def mul(u, v):
        # u, v are 3-tuples
        # Expand to degree 4
        r = [0]*5
        for i in range(3):
            for j in range(3):
                r[i+j] = (r[i+j] + u[i]*v[j]) % q
        # Reduce: x^3 = -a*x^2 - b*x - c
        # x^4 = x * x^3 = x*(-a*x^2 - b*x - c) = -a*x^3 - b*x^2 - c*x
        #     = -a*(-a*x^2 - b*x - c) - b*x^2 - c*x
        #     = (a^2 - b)*x^2 + (a*b - c)*x + a*c
        # So r[4] coefficient times this:
        if r[4]:
            r4 = r[4]
            r[2] = (r[2] + r4*(a_coef*a_coef - b_coef)) % q
            r[1] = (r[1] + r4*(a_coef*b_coef - c_coef)) % q
            r[0] = (r[0] + r4*a_coef*c_coef) % q
        if r[3]:
            r3 = r[3]
            r[2] = (r[2] - r3*a_coef) % q
            r[1] = (r[1] - r3*b_coef) % q
            r[0] = (r[0] - r3*c_coef) % q
        return (r[0] % q, r[1] % q, r[2] % q)

    # x is a primitive element? Usually yes for random irreducible cubic. Let's verify by computing its order.
    # Order divides q^3 - 1. We want primitive (order q^3 - 1).
    N_mult = q**3 - 1
    g = (0, 1, 0)  # x
    # Find order: smallest k > 0 with g^k = (1,0,0)
    cur = (1, 0, 0)
    powers = [cur]
    for k in range(1, N_mult + 1):
        cur = mul(cur, g)
        if cur == (1, 0, 0):
            order_x = k
            break
    else:
        order_x = N_mult

    if order_x != N_mult:
        # x is not primitive; find another primitive by random search
        random.seed(42)
        primitive = None
        # Try elements g = (a0, a1, a2) of order N_mult
        # Factor N_mult and check order conditions
        # For simplicity, just try a few random elements
        from sympy import factorint
        fac = list(factorint(N_mult).keys())
        for _ in range(200):
            cand = (random.randint(0,q-1), random.randint(0,q-1), random.randint(0,q-1))
            if cand == (0,0,0): continue
            ok = True
            for p in fac:
                # Check g^(N_mult / p) != 1
                e = N_mult // p
                # Fast exponentiation
                base = cand
                result = (1,0,0)
                while e > 0:
                    if e & 1: result = mul(result, base)
                    base = mul(base, base)
                    e >>= 1
                if result == (1,0,0):
                    ok = False
                    break
            if ok:
                primitive = cand
                break
        if primitive is None:
            raise RuntimeError("No primitive element found")
        g = primitive

    # Now build the Singer difference set.
    # Powers of g give cyclic group of order q^3-1.
    # 1-dim subspaces of GF(q^3) (as 3-dim vector space over GF(q)) are indexed by g^i / GF(q)*.
    # Quotient gives cyclic group of order (q^3-1)/(q-1) = q^2+q+1.
    # Singer set: indices i in [0, q^2+q] such that g^i lies in a fixed 2-dim subspace.
    # Standard choice: subspace V = span{1, x} = {(a, b, 0): a, b in GF(q)}.
    # We collect i mod (q^2+q+1) such that g^i has third coordinate 0.

    M = q*q + q + 1
    S = []
    cur = (1, 0, 0)
    for i in range(N_mult):
        if cur[2] == 0:
            S.append(i % M)
        cur = mul(cur, g)
    S = sorted(set(S))
    return S, M

if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 31
    S, M = singer_set_prime(q)
    print(f"q = {q}, M = {M}, |S| = {len(S)} (expected {q+1})")
    print(f"S = {S}")
    # Verify Sidon property in Z/M: all pairwise differences distinct
    diffs = set()
    ok = True
    for i in range(len(S)):
        for j in range(len(S)):
            if i == j: continue
            d = (S[i] - S[j]) % M
            if d in diffs:
                ok = False
                break
            diffs.add(d)
        if not ok: break
    print(f"Singer property in Z/{M}: {ok}")
