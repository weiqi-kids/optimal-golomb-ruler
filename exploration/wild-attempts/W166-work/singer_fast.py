"""
Fast Singer difference set construction for prime q.
Uses GF(q^3) arithmetic with packed coordinates (e0 + e1*q + e2*q^2).
Key optimization: precompute exp table, use index arithmetic.

Time complexity: O(q^3) for table build (since we iterate q^3-1 powers).
For q=1000, q^3 = 1e9 which is too slow. But for q up to ~300, doable in 30s.

Alternative: Use Galois polynomial library / sympy for q up to ~300.

For LARGER N (e.g., 10^6), we use:
  Singer at q=503 gives M = 253009, |S|=504.
  Singer at q=997 gives M = 994013, |S|=998.
  Singer at q=1009 gives M = 1019099, |S|=1010.

We need q ~ sqrt(N). For N=10^6, q ~ 1000. Building Singer at q=1000 means 10^9 mults => too slow in pure Python.

Strategy: use q in [200, 500] range, M in [4e4, 2.5e5]. Then ask "can we do better than Singer plus augmentation"?

We focus on q ~ 100-300 where computation is tractable (~minutes).
"""
import sys, time
sys.path.insert(0, '.')

# Reuse singer_set_prime from singer.py but optimize the inner loop
def singer_set_prime_fast(q, verbose=False):
    """Build Singer set for prime q using packed GF(q^3) arithmetic."""
    # Find irreducible cubic f(x) = x^3 + a*x^2 + b*x + c over GF(q)
    # via no GF(q) root condition.
    def has_root(a, b, c, q):
        for x in range(q):
            v = (x*x*x + a*x*x + b*x + c) % q
            if v == 0: return True
        return False

    # Search systematically for irreducible
    irr = None
    # Try c=1, vary a,b
    for c in range(1, q):
        for a in range(q):
            for b in range(q):
                if not has_root(a, b, c, q):
                    irr = (a, b, c)
                    break
            if irr: break
        if irr: break
    if irr is None:
        raise RuntimeError(f"No irreducible cubic over GF({q})")
    a, b, c = irr
    if verbose:
        print(f"  Irreducible: x^3 + {a}x^2 + {b}x + {c} over GF({q})")

    # GF(q^3) arithmetic
    # Represent elements as (e0, e1, e2): e0 + e1*x + e2*x^2.
    # x^3 = -a*x^2 - b*x - c (mod f)
    # We need fast multiplication. Precompute:
    #   x^3 -> (-c, -b, -a) mod q
    #   x^4 -> x*x^3 = -a*x^3 - b*x^2 - c*x
    #            = -a*(-c, -b, -a) + (0, -c, -b)
    #            = (a*c, a*b - c, a*a - b)
    # We'll use generic multiplication; it's fast.

    neg_a = (-a) % q
    neg_b = (-b) % q
    neg_c = (-c) % q

    def mul(u0, u1, u2, v0, v1, v2):
        # Polynomial multiply degree <=2 * degree <=2 -> degree <=4
        r0 = u0*v0
        r1 = u0*v1 + u1*v0
        r2 = u0*v2 + u1*v1 + u2*v0
        r3 = u1*v2 + u2*v1
        r4 = u2*v2
        # Reduce x^4: x^4 = (a*c) + (a*b - c)*x + (a*a - b)*x^2
        r0 += r4 * a * c
        r1 += r4 * (a*b - c)
        r2 += r4 * (a*a - b)
        # Reduce x^3: x^3 = -c - b*x - a*x^2
        r0 += r3 * (-c)
        r1 += r3 * (-b)
        r2 += r3 * (-a)
        return r0 % q, r1 % q, r2 % q

    # Find primitive element: start with x = (0,1,0), check order.
    N_mult = q**3 - 1
    # We need order N_mult. Factor N_mult.
    from sympy import factorint
    primes = list(factorint(N_mult).keys())

    def order_check(g0, g1, g2):
        """Check if (g0,g1,g2) has order N_mult."""
        for p in primes:
            e = N_mult // p
            # Compute g^e
            r0, r1, r2 = 1, 0, 0
            b0, b1, b2 = g0, g1, g2
            ee = e
            while ee > 0:
                if ee & 1:
                    r0, r1, r2 = mul(r0, r1, r2, b0, b1, b2)
                b0, b1, b2 = mul(b0, b1, b2, b0, b1, b2)
                ee >>= 1
            if (r0, r1, r2) == (1, 0, 0):
                return False
        return True

    # Try x first
    if order_check(0, 1, 0):
        g = (0, 1, 0)
    else:
        # Search
        import random
        random.seed(42)
        g = None
        for _ in range(500):
            cand = (random.randint(0,q-1), random.randint(0,q-1), random.randint(0,q-1))
            if cand == (0,0,0): continue
            if order_check(*cand):
                g = cand
                break
        if g is None:
            raise RuntimeError("No primitive element")
    if verbose:
        print(f"  Primitive: {g}")

    # Build Singer set: indices i in [0, N_mult) such that g^i has e2 = 0 (in subspace span{1, x}).
    # Then reduce mod M = q^2+q+1.
    M = q*q + q + 1
    g0, g1, g2 = g
    c0, c1, c2 = 1, 0, 0
    S = []
    t0 = time.time()
    for i in range(N_mult):
        if c2 == 0:
            S.append(i % M)
        c0, c1, c2 = mul(c0, c1, c2, g0, g1, g2)
    if verbose:
        print(f"  Exp loop time: {time.time()-t0:.1f}s")
    S = sorted(set(S))
    assert len(S) == q+1, f"Expected {q+1} elements, got {len(S)}"
    return S, M


if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 53
    t0 = time.time()
    S, M = singer_set_prime_fast(q, verbose=True)
    print(f"q={q}, M={M}, |S|={len(S)}, total time: {time.time()-t0:.1f}s")
    # Sanity check: all differences distinct mod M
    diffs = set()
    n = len(S)
    for i in range(n):
        for j in range(n):
            if i==j: continue
            d = (S[i]-S[j])%M
            assert d not in diffs, f"Repeated diff {d}"
            diffs.add(d)
    print(f"Verified Sidon mod {M}: {len(diffs)} distinct nonzero differences = {n*(n-1)}")
