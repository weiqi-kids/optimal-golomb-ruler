"""Singer Sidon set - need PRIMITIVE polynomial (not just irreducible) so alpha generates F_{q^3}^*."""
import itertools, math
from collections import Counter

def is_prime(q):
    if q < 2: return False
    for p in range(2, int(q**0.5)+1):
        if q % p == 0: return False
    return True

def mul_mod_cubic(p1, p2, cubic, q):
    """Multiply [c0,c1,c2] x [c0,c1,c2] mod (x^3 + a x^2 + b x + c) over F_q."""
    a, b, c = cubic
    r = [0]*5
    for i in range(3):
        for j in range(3):
            r[i+j] = (r[i+j] + p1[i]*p2[j]) % q
    # reduce x^4 first, then x^3
    # x^3 = -a x^2 - b x - c
    # x^4 = x * x^3 = -a x^3 - b x^2 - c x = -a(-a x^2 - b x - c) - b x^2 - c x
    #     = (a^2 - b) x^2 + (a b - c) x + a c
    # apply to r[4]:
    coef4 = r[4]
    r[2] = (r[2] + coef4 * (a*a - b)) % q
    r[1] = (r[1] + coef4 * (a*b - c)) % q
    r[0] = (r[0] + coef4 * (a*c)) % q
    r[4] = 0
    coef3 = r[3]
    r[2] = (r[2] - coef3 * a) % q
    r[1] = (r[1] - coef3 * b) % q
    r[0] = (r[0] - coef3 * c) % q
    r[3] = 0
    return [x % q for x in r[:3]]

def is_irreducible_cubic(cubic, q):
    a,b,c = cubic
    for x in range(q):
        if (x*x*x + a*x*x + b*x + c) % q == 0: return False
    return True

def order_of_alpha(cubic, q):
    """Compute multiplicative order of alpha = x in F_q[x]/(cubic)."""
    target = q**3 - 1
    one = [1,0,0]
    cur = [0,1,0]  # alpha
    for i in range(1, target+1):
        if cur == one:
            return i
        cur = mul_mod_cubic(cur, [0,1,0], cubic, q)
    return None

def primitive_cubic(q):
    """Find a cubic x^3 + ax^2 + bx + c such that x is a primitive root of F_{q^3}."""
    target = q**3 - 1
    for a, b, c in itertools.product(range(q), repeat=3):
        if not is_irreducible_cubic((a,b,c), q): continue
        if order_of_alpha((a,b,c), q) == target:
            return (a,b,c)
    return None

def singer_set(q):
    n = q*q + q + 1
    cubic = primitive_cubic(q)
    if cubic is None:
        raise ValueError(f"no primitive cubic for q={q}")
    cur = [1,0,0]
    S = set()
    alpha = [0,1,0]
    for i in range(q**3 - 1):
        if cur[2] == 0:
            S.add(i % n)
        cur = mul_mod_cubic(cur, alpha, cubic, q)
    return sorted(S)

def verify_perfect_diff_set(S, n):
    diffs = Counter()
    for a in S:
        for b in S:
            if a != b:
                diffs[(a-b) % n] += 1
    # every nonzero element should appear exactly once
    return all(diffs[d] == 1 for d in range(1, n))

if __name__ == "__main__":
    for q in [2,3,4,5,7,8,9,11]:
        # try primes only for now (q^3 ext via cubic)
        if not is_prime(q): continue
        n = q*q+q+1
        try:
            S = singer_set(q)
            ok = verify_perfect_diff_set(S, n)
            print(f"q={q}, n={n}, |S|={len(S)} (expected {q+1}), perfect: {ok}")
            print(f"  S mod {n} = {S}")
        except Exception as e:
            print(f"q={q}: ERROR {e}")
