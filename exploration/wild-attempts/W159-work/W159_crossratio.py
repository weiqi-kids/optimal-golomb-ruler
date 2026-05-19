#!/usr/bin/env python3
"""
W159: Cross-ratio dispersion analysis for Sidon sets.

Cross-ratio (in F_p): [a:b;c:d] = (a-c)(b-d) / ((a-d)(b-c))  mod p
Defined for distinct a,b,c,d.

For Sidon S, X(S) = { [s_i:s_j;s_l:s_m] : i,j,l,m distinct in [k] }.

We compute:
 1. Singer Sidon sets for q in {3,5,7,11,13}
 2. Compare |X(S)| with k^4 (the trivial upper bound on ordered 4-tuples)
 3. Compare with random Sidon sets of the same size
 4. Empirical exponent c in |X(S)| ~ k^c
"""

import itertools
import random
from math import gcd, log
from fractions import Fraction


# ------------- modular helpers -------------

def modinv(a, p):
    """Inverse of a mod p, raises if not invertible."""
    a = a % p
    if a == 0:
        raise ZeroDivisionError(f"0 has no inverse mod {p}")
    return pow(a, p - 2, p)


def cross_ratio_mod(a, b, c, d, p):
    """[a:b;c:d] = (a-c)(b-d) * inv((a-d)(b-c)) mod p.
    Returns None if any of (a-d),(b-c),(a-c),(b-d) is 0 mod p (collinear/coincident in projective sense).
    """
    num = ((a - c) % p) * ((b - d) % p) % p
    den = ((a - d) % p) * ((b - c) % p) % p
    if den == 0:
        return None  # undefined (degenerate)
    return num * modinv(den, p) % p


# ------------- Singer construction -------------

def primitive_poly_F_q3_over_Fq(q):
    """Return a list (coeffs of irreducible monic poly of deg 3 over F_q).
    For small q we just try x^3 + a*x + b irreducible.
    Return (coefs in order [c0, c1, c2], with x^3 + c2 x^2 + c1 x + c0).
    """
    # Use sympy for small q reliability.
    from sympy import GF, Poly, symbols, gf_irreducible_p, gf_irreducible
    x = symbols('x')
    F = GF(q)
    # gf_irreducible(n, q, ZZ) gives a random irreducible of degree n
    from sympy.polys.galoistools import gf_irreducible
    from sympy.polys.domains import ZZ
    poly_coeffs = gf_irreducible(3, q, ZZ)  # leading coeff 1, len 4
    return poly_coeffs  # [1, a2, a1, a0]


def singer_set(q):
    """Construct a Singer Sidon set in Z/N where N = q^2+q+1, of size q+1.

    Build F_{q^3} = F_q[x]/(f(x)) for irreducible f. The multiplicative group has order q^3 - 1 = (q-1)(q^2+q+1).
    Take a generator g of F_{q^3}^*; let h = g^(q-1) -- order q^2+q+1.
    The Singer difference set is the set of i in Z/(q^2+q+1) for which h^i lies in the "F_q-line" F_q (or any fixed 1-dim subspace).
    Standard recipe: D = { i : g^i has trace 0 } or similar; we use "i such that h^i has x-coordinate 0" type recipes.

    Simpler explicit construction: take alpha generator of F_{q^3}^*.
    Sidon set S = { log_alpha(beta) mod (q^2+q+1) : beta in fixed 1-dim F_q-subspace of F_{q^3} },
    excluding 0.
    """
    from sympy.polys.galoistools import gf_irreducible, gf_mul, gf_rem, gf_pow
    from sympy.polys.domains import ZZ

    N = q * q + q + 1
    # f(x) irreducible of degree 3 over F_q
    f = gf_irreducible(3, q, ZZ)  # list, leading first

    # Build multiplicative table for F_{q^3} = F_q[x]/(f).
    # Represent element as [c0, c1, c2] meaning c0 + c1 x + c2 x^2 (least significant first).
    # sympy gf uses leading-coeff-first; we'll do our own conversion.
    # Convert f (leading first, deg 3 => len 4) to coefficient list low-to-high of length 3 modulus poly.
    # f = [1, a2, a1, a0] means x^3 + a2 x^2 + a1 x + a0 = 0 => x^3 = -a2 x^2 - a1 x - a0
    a2, a1, a0 = f[1] % q, f[2] % q, f[3] % q
    # Subst: x^3 = -a2 x^2 - a1 x - a0  (mod q)
    x3_sub = [(-a0) % q, (-a1) % q, (-a2) % q]  # low-to-high

    def mul(u, v):
        # u, v are length-3 lists
        # full product: length-5 then reduce
        prod = [0] * 5
        for i in range(3):
            for j in range(3):
                prod[i + j] = (prod[i + j] + u[i] * v[j]) % q
        # reduce: x^4 = x * x^3 = x * x3_sub_poly; x^3 = x3_sub directly
        # prod[4] * x^4 + prod[3] * x^3 + ...
        # x^3 = x3_sub
        # x^4 = x * x^3 = x * (x3_sub[0] + x3_sub[1] x + x3_sub[2] x^2)
        #     = x3_sub[0] x + x3_sub[1] x^2 + x3_sub[2] x^3
        #     = x3_sub[0] x + x3_sub[1] x^2 + x3_sub[2]*(x3_sub)
        # do it iteratively
        # First handle x^4
        if prod[4] != 0:
            c = prod[4]
            # x^4 = c*x * x3_sub
            # add c * x * x3_sub  (shift x3_sub by 1)
            for k in range(3):
                prod[1 + k] = (prod[1 + k] + c * x3_sub[k]) % q
            prod[4] = 0
        # Then handle x^3
        if prod[3] != 0:
            c = prod[3]
            for k in range(3):
                prod[k] = (prod[k] + c * x3_sub[k]) % q
            prod[3] = 0
        return prod[:3]

    one = [1, 0, 0]
    x_elt = [0, 1, 0]

    # Find a generator g of F_{q^3}^*; order should be q^3 - 1.
    order = q ** 3 - 1
    # Use trial: try elements in order and check element to the order/r is not identity for each prime factor r of order.
    from sympy import factorint
    primes = list(factorint(order).keys())

    def pow_elt(u, e):
        # binary exponent
        result = [1, 0, 0]
        base = u[:]
        while e > 0:
            if e & 1:
                result = mul(result, base)
            base = mul(base, base)
            e >>= 1
        return result

    def is_generator(u):
        for r in primes:
            if pow_elt(u, order // r) == one:
                return False
        return True

    # Try x, x+1, x+2, ... 0+x, etc.
    g = None
    for trial in itertools.product(range(q), range(q), range(q)):
        if trial == (0, 0, 0):
            continue
        cand = list(trial)
        if is_generator(cand):
            g = cand
            break
    assert g is not None, "no generator found"

    # h = g^(q-1) has order N = q^2+q+1
    h = pow_elt(g, q - 1)
    # (No need to build a full log table — we scan h^i for i in [0..N))

    # Singer set: take 1-dim F_q-subspace L of F_{q^3}, look at S = { log_h(v) mod N : v in L \ {0} }.
    # Simplest line: L = F_q * 1, i.e. multiples of 1 ([1,0,0]). But that gives q-1 elements modulo N (all powers of h that lie in F_q).
    # Actually the standard singer line is the F_q-points of a projective line.
    # We want q+1 elements (Singer size).
    # Take L = F_q-span of {1, x}? That's 2-dim F_q subspace, with q^2 - 1 non-zero elements -> we'd get too many.
    # The Singer difference set: project F_{q^3} -> PG(2,q) = nonzero classes mod F_q^*.
    # |PG(2,q)| = (q^3-1)/(q-1) = q^2+q+1 = N.
    # PG(1,q) ⊂ PG(2,q) has q+1 elements -> Singer set.
    # In log: h has order N = number of projective points. So 1-1 correspondence: projective class of g^i <-> i mod N.
    # We need to find which residues i correspond to a fixed projective line in PG(2,q).
    # Choose hyperplane H = { (a,b,c) ∈ F_q^3 : c = 0 }, i.e. 2-d F_q-subspace; nonzero elements form a line in PG(2,q) of size q+1.
    # Each element in F_{q^3} is c0 + c1 x + c2 x^2 — coordinates (c0, c1, c2). The hyperplane c2=0 has q^2-1 nonzero elements, all multiples of h.

    # Correct Singer construction (Singer 1938 / Hall):
    # F_{q^3}^* is cyclic of order q^3-1 = (q-1) * N where N = q^2+q+1.
    # F_q^* is the unique subgroup of order q-1, namely {g^(jN) : 0 ≤ j < q-1}.
    # PG(2,q) ≅ F_{q^3}^* / F_q^* is cyclic of order N, with class of g^i labelled by i mod N.
    # The Singer difference set: take a fixed projective line (= 2-dim F_q-subspace L of F_{q^3}, here {c2 = 0}),
    # consisting of q+1 projective points. Their labels in Z/N form the Singer set, which is a (N, q+1, 1)-perfect
    # difference set.
    # Iterate g^i, i = 0..q^3-2 (full multiplicative group), and record { i mod N : g^i ∈ L }.
    S = set()
    cur = [1, 0, 0]  # g^0 = 1
    for i in range(q ** 3 - 1):
        if cur[2] == 0:  # in hyperplane L = {c2 = 0}
            S.add(i % N)
        cur = mul(cur, g)
    # Actually: the hyperplane c2=0 has q^2-1 nonzero elements; each projective class (line through origin) has q-1 elements; so it contains (q^2-1)/(q-1) = q+1 projective classes. Multiplication by F_q^* corresponds to multiplication by h^((q^2+q+1)/k for some k? Actually F_q^* ⊂ F_{q^3}^* maps to subgroup of order q-1 of (Z/(q^3-1)).)
    # In our table, h has order N; elements of F_q^* are NOT generated by h. So multiplying by F_q^* doesn't preserve the discrete log mod N (it does shift by multiples of g^(N) where g^N has order (q^3-1)/N = q-1, exactly F_q^*).
    # So in fact: projecting elements of (hyperplane \ {0}) mod F_q^* gives q+1 distinct values mod N.
    # We must dedupe: yes, set S does that.

    # Debug: print actual size and verify Sidon
    if len(S) != q + 1:
        # Possibly h is not order exactly N (could be smaller divisor).
        # Let's reduce S modulo: keep first q+1 distinct residues.
        # Actually, the issue might be that h's order divides q^2+q+1 but isn't equal.
        # In that case, h^i ranges over a subgroup. We'll truncate.
        # But correctness requires order(h) = N. Let's just assert.
        print(f"    [warn q={q}] |S| = {len(S)}, expected {q+1}")
    return N, sorted(S)


def is_sidon(S, N):
    """Check Sidon property in Z/N."""
    diffs = set()
    Slist = list(S)
    for i in range(len(Slist)):
        for j in range(len(Slist)):
            if i == j:
                continue
            d = (Slist[i] - Slist[j]) % N
            if d in diffs:
                return False
            diffs.add(d)
    return True


# ------------- cross-ratio set computation -------------

def compute_X(S, p):
    """Compute X(S) as a set of cross-ratio values mod p, over ordered 4-tuples of distinct elements."""
    X = set()
    Slist = list(S)
    k = len(Slist)
    for (i, j, l, m) in itertools.permutations(range(k), 4):
        cr = cross_ratio_mod(Slist[i], Slist[j], Slist[l], Slist[m], p)
        if cr is not None:
            X.add(cr)
    return X


def compute_X_multiset(S, p):
    """Compute X(S) with multiplicities."""
    from collections import Counter
    counts = Counter()
    Slist = list(S)
    k = len(Slist)
    for (i, j, l, m) in itertools.permutations(range(k), 4):
        cr = cross_ratio_mod(Slist[i], Slist[j], Slist[l], Slist[m], p)
        if cr is not None:
            counts[cr] += 1
    return counts


# ------------- random Sidon -------------

def random_sidon(N, k, max_tries=2000, seed=None):
    """Greedy-random Sidon set of size <= k in Z/N. Returns the achieved set."""
    rng = random.Random(seed)
    for _ in range(max_tries):
        S = []
        diffs = set()
        candidates = list(range(N))
        rng.shuffle(candidates)
        for x in candidates:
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
                if len(S) >= k:
                    return sorted(S)
        if len(S) >= k:
            return sorted(S)
    return sorted(S)  # whatever we got


# ------------- Experiments -------------

def experiment_singer():
    print("\n========== §2. Singer cross-ratio computation ==========\n")
    results = []
    from sympy import isprime as _isp
    for q in [2, 3, 5, 7, 11, 13, 17, 19]:
        if not _isp(q):
            continue
        N, S = singer_set(q)
        k = len(S)
        if not is_sidon(S, N):
            print(f"  q={q}: NOT Sidon (skipping)")
            continue
        # X(S) requires F_p arithmetic; works when N is prime. For composite N, cross-ratios
        # are still defined as elements of Z/N when denominators are units.
        from sympy import isprime, factorint
        is_p = isprime(N)
        # We'll compute X(S) mod N when N is prime; for composite N, mod the largest prime factor.
        if is_p:
            p = N
            X = compute_X(S, p)
            multi = compute_X_multiset(S, p)
            num_ordered = sum(multi.values())  # = 24 * C(k,4) - degenerate
            max_mult = max(multi.values()) if multi else 0
            avg_mult = num_ordered / len(X) if X else 0
            results.append((q, N, k, len(X), num_ordered, max_mult, avg_mult, p))
            print(f"  q={q}  N={N} (prime)  k={k}  |X(S)|={len(X)}  ordered 4-tuples (non-deg) = {num_ordered}  max_mult={max_mult}  avg_mult={avg_mult:.2f}")
            print(f"           k^4 = {k**4}, C(k,4)*24 = {24 * k * (k - 1) * (k - 2) * (k - 3) // 24}, ratio |X|/k = {len(X) / k:.3f}, |X|/N = {len(X) / N:.3f}")
        else:
            # Use largest prime factor (most info-rich)
            pf = max(factorint(N).keys())
            p = pf
            # The cross-ratio in Z/N reduces mod p, so we just compute mod p (and skip 4-tuples where denominators are non-units).
            X = compute_X(S, p)
            num_ordered = 24 * (k * (k - 1) * (k - 2) * (k - 3) // 24)
            print(f"  q={q}  N={N} (composite, factor base p={p})  k={k}  |X(S) mod p|={len(X)}")
            results.append((q, N, k, len(X), num_ordered, None, None, p))
    return results


def experiment_random(N_list, samples=20):
    print("\n========== §3. Random Sidon comparison ==========\n")
    from sympy import isprime
    rows = []
    for N in N_list:
        if not isprime(N):
            continue
        # Lindstrom-ish: choose target k ~ sqrt(N)
        target_k = int(N ** 0.5)
        if target_k < 4:
            continue
        sizes = []
        Xsizes = []
        for s in range(samples):
            S = random_sidon(N, target_k, seed=s + 100)
            k = len(S)
            X = compute_X(S, N)
            sizes.append(k)
            Xsizes.append(len(X))
        avg_k = sum(sizes) / len(sizes)
        avg_X = sum(Xsizes) / len(Xsizes)
        print(f"  N={N}: avg k={avg_k:.2f}, avg |X|={avg_X:.1f}, k^4={avg_k**4:.0f}, |X|/k^4={avg_X / avg_k**4:.3f}, |X|/N={avg_X / N:.3f}")
        rows.append((N, avg_k, avg_X))
    return rows


def fit_exponent(data):
    """Given list of (k, X) pairs, fit X = c * k^a, return a."""
    import math
    pts = [(math.log(k), math.log(X)) for (k, X) in data if k > 1 and X > 1]
    n = len(pts)
    if n < 2:
        return None
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    num = sum((xs[i] - mean_x) * (ys[i] - mean_y) for i in range(n))
    den = sum((xs[i] - mean_x) ** 2 for i in range(n))
    return num / den if den else None


if __name__ == "__main__":
    singer_res = experiment_singer()
    # Extract (k, |X|) for prime-N Singer rows
    singer_kX = [(r[2], r[3]) for r in singer_res if r[3] > 0]
    a_singer = fit_exponent(singer_kX)
    print(f"\n  Singer empirical exponent: |X(S)| ~ k^{a_singer:.3f}\n" if a_singer else "")

    # Random Sidon
    rand_res = experiment_random([13, 31, 43, 67, 73, 89, 97, 113, 127, 157, 211], samples=10)
    # Extract
    rand_kX = [(r[1], r[2]) for r in rand_res]
    a_rand = fit_exponent(rand_kX)
    print(f"\n  Random empirical exponent: |X(S)| ~ k^{a_rand:.3f}\n" if a_rand else "")
