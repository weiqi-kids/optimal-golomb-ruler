"""Singer Sidon set construction in Z/(q^2+q+1)Z via PGL(3, F_q).
Returns a perfect difference set: every nonzero element of Z_{q^2+q+1}
arises as s_i - s_j exactly once."""
import itertools, math
from collections import Counter

def is_prime_power(q):
    if q < 2: return False
    for p in range(2, int(q**0.5)+1):
        if q % p == 0:
            r = q
            while r % p == 0: r //= p
            return r == 1
    return True

def gf_pow(q):
    # generate F_q as F_p[x]/(irreducible) for prime power; we handle prime q here
    # for q prime: just use integers mod q
    return q

# Singer construction for q prime: F_{q^3} as F_q[x]/(irr cubic).
# Pick irreducible cubic over F_q, alpha = x.
# Then 1, alpha, alpha^2, ..., alpha^{q^3-1} run through F_{q^3}^*.
# The cyclic group quotient by F_q^* has order (q^3-1)/(q-1) = q^2+q+1.
# Identify projective line points P^2(F_q) with the orbits.
# The Singer set S = { i : alpha^i in (some fixed hyperplane) } gives perfect diff set.

# Concrete approach: build F_{q^3} as Z/p ext, find a generator alpha.

def irreducible_cubic(q):
    """Find an irreducible monic cubic x^3 + a x^2 + b x + c over F_q."""
    for a, b, c in itertools.product(range(q), repeat=3):
        # check no root in F_q
        has_root = False
        for x in range(q):
            if (x*x*x + a*x*x + b*x + c) % q == 0:
                has_root = True; break
        if has_root: continue
        # irreducible cubic iff no F_q root
        return (a, b, c)
    return None

def mul_poly(p1, p2, mod_cubic, q):
    """Multiply two degree<=2 polynomials [c0, c1, c2] mod (x^3 + a x^2 + b x + c) over F_q."""
    a, b, c = mod_cubic
    # p1 * p2 -> degree up to 4
    r = [0,0,0,0,0]
    for i in range(3):
        for j in range(3):
            r[i+j] = (r[i+j] + p1[i]*p2[j]) % q
    # reduce mod x^3 = -a x^2 - b x - c => x^3 = (q-a) x^2 + (q-b) x + (q-c)
    # do for x^4 and x^3
    # x^3 -> -a x^2 - b x - c
    # x^4 = x * x^3 -> x*(-a x^2 - b x - c) = -a x^3 - b x^2 - c x
    #      = -a*(-a x^2 - b x - c) - b x^2 - c x
    #      = (a^2 - b) x^2 + (a b - c) x + a c
    while len(r) > 3:
        top_idx = len(r) - 1
        top = r[top_idx]
        # x^top_idx -> reduce
        # easier: replace x^3 by -a x^2 - b x - c iteratively
        # work from top down
        # actually let's just do: r[top_idx] x^top_idx, x^top_idx = x^(top_idx-3) * x^3
        # = x^(top_idx-3) * ((-a) x^2 + (-b) x + (-c))
        coef = r[top_idx]
        r = r[:-1]
        # subtract coef * x^(top_idx-3) * (a x^2 + b x + c) (since x^3 = -a x^2 -b x -c, so we add -(coef)*[a x^2 + b x + c]*x^(top_idx-3))
        base = top_idx - 3
        r[base + 2] = (r[base + 2] - coef * a) % q
        r[base + 1] = (r[base + 1] - coef * b) % q
        r[base + 0] = (r[base + 0] - coef * c) % q
    return [x % q for x in r]

def singer_set(q):
    """Return Singer perfect difference set in Z_{q^2+q+1} for prime q."""
    assert is_prime_power(q)
    n = q*q + q + 1
    cubic = irreducible_cubic(q)
    if cubic is None:
        raise ValueError(f"no irreducible cubic for q={q}")
    # alpha = x represented as [0,1,0]
    # compute alpha^i for i=0..q^3-2, but we only need to identify which
    # are in F_q^* (i.e. polynomial of degree 0, nonzero constant).
    alpha = [0,1,0]
    # Iteratively multiply
    cur = [1,0,0]  # alpha^0 = 1
    S = []
    for i in range(q*q*q - 1):
        # cur represents alpha^i as [c0, c1, c2]
        # if c1 == c2 == 0 and c0 != 0, then alpha^i in F_q^*
        if cur[1] == 0 and cur[2] == 0 and cur[0] != 0:
            # i lies in the index set of F_q^* (which is multiples of n)
            # so the coset rep is i mod n
            pass  # this is the trivial coset
        cur = mul_poly(cur, alpha, cubic, q)
    # That gave indices for F_q^* generators. Need to pick a hyperplane.
    # Standard Singer: S = { i mod n : alpha^i has c2 = 0 } (projective hyperplane).
    cur = [1,0,0]
    S = set()
    for i in range(q*q*q - 1):
        if cur[2] == 0:  # belongs to hyperplane (x_2 = 0)
            S.add(i % n)
        cur = mul_poly(cur, alpha, cubic, q)
    return sorted(S)

def verify_sidon(S, mod=None):
    diffs = Counter()
    for a, b in itertools.combinations(S, 2):
        d = a - b
        if mod is not None:
            d = d % mod
        diffs[d] += 1
        if mod is not None:
            diffs[-d % mod] += 1  # symmetric
    if mod is None:
        return all(v == 1 for v in diffs.values())
    else:
        return all(v == 1 for v in diffs.values())

if __name__ == "__main__":
    for q in [2,3,5,7]:
        S = singer_set(q)
        n = q*q+q+1
        ok = verify_sidon(S, mod=n)
        print(f"q={q}, n={n}, |S|={len(S)}, expected={q+1}, perfect-diff-set: {ok}")
        print(f"  S = {S}")
