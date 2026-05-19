"""
Faster Singer construction using GF(q) precomputed multiplication tables.
For q < 1000, we can store the full multiplication table for GF(q^3) elements as 3-tuples.
But q^3 elements is ~ 10^9 for q=1000 -- too much memory.

Alternative: keep the polynomial multiplication, but use C-like numpy ops.

Best approach: use sympy.polys.galoistools or just write C via ctypes.
Simpler: use sympy.GF directly.
"""
import sys, time, math, random

def singer_via_sympy(q):
    """Use sympy GF(q^3) to build Singer set."""
    from sympy import GF, Poly, symbols, Symbol
    from sympy.polys.galoistools import gf_pow, gf_mul, gf_rem
    from sympy.polys.domains import ZZ
    from sympy import nextprime

    # Find irreducible cubic f(x) over GF(q)
    # f(x) = x^3 + a x^2 + b x + c
    def has_root(a, b, c):
        for x in range(q):
            v = (x*x*x + a*x*x + b*x + c) % q
            if v == 0: return True
        return False

    irr_coefs = None
    for c in range(1, q):
        for a in range(q):
            for b in range(q):
                if not has_root(a, b, c):
                    irr_coefs = (a, b, c)
                    break
            if irr_coefs: break
        if irr_coefs: break
    a, b, c = irr_coefs
    f = [1, a, b, c]  # x^3 + a x^2 + b x + c, as coefficient list (highest first)

    # Singer set construction via gf_pow
    # Element: polynomial p(x) of degree <= 2 in GF(q)[x] / f(x)
    # Multiplicative order is q^3 - 1.
    # We want indices i s.t. x^i has degree-2 coefficient 0.

    M = q*q + q + 1
    N_mult = q**3 - 1

    # Use gf_pow: (g, e, f, p, ZZ)
    g = [1, 0]  # x as polynomial (highest first): x = [1, 0]
    # Iterate i from 0 to N_mult-1, build x^i incrementally.
    # current = x^i = result. Start at i=0: current = [1] (constant 1).
    current = [1]  # 1
    S = []
    t0 = time.time()
    for i in range(N_mult):
        # Coefficient list "current" represents polynomial. We want degree-2 coefficient = 0.
        # If len(current) <= 2: degree-2 coefficient is 0 implicitly.
        deg2_coef = 0 if len(current) < 3 else current[0]
        if deg2_coef == 0:
            S.append(i % M)
        # Multiply by x: shift by appending 0
        current = current + [0]
        # Reduce modulo f
        current = gf_rem(current, f, q, ZZ)
        if (i+1) % 100000 == 0:
            print(f"  {i+1}/{N_mult} ({(i+1)/N_mult*100:.1f}%), elapsed {time.time()-t0:.1f}s")
    S = sorted(set(S))
    print(f"  Singer build: {time.time()-t0:.1f}s, |S|={len(S)}")
    return S, M

if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 401
    S, M = singer_via_sympy(q)
    print(f"q={q}, M={M}, |S|={len(S)}")
