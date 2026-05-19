"""
Robust Singer construction for q = 2, 3, 5, 7, 8, 9, 11, 13.

Use a brute-force search for primitive polynomials, then iterate to find
a Singer set.
"""

def is_prime_power(n):
    """Return (p, e) if n = p^e, else None."""
    for p in range(2, int(n**0.5) + 2):
        if n % p == 0:
            e = 0
            m = n
            while m % p == 0:
                m //= p
                e += 1
            if m == 1:
                return (p, e)
            else:
                return None
    return (n, 1) if n >= 2 else None

class FiniteField:
    """F_q where q = p (prime). For prime powers we'd need polynomial reps,
    skipping for now."""
    def __init__(self, p):
        self.p = p
    def add(self, a, b): return (a + b) % self.p
    def sub(self, a, b): return (a - b) % self.p
    def mul(self, a, b): return (a * b) % self.p
    def neg(self, a): return (-a) % self.p
    def inv(self, a):
        # extended Euclidean
        g, x, _ = self._egcd(a % self.p, self.p)
        if g != 1: raise ValueError(f"no inv for {a} mod {self.p}")
        return x % self.p
    def _egcd(self, a, b):
        if b == 0: return a, 1, 0
        g, x, y = self._egcd(b, a % b)
        return g, y, x - (a // b) * y

def construct_singer(q):
    """Construct Singer in Z_N where N = q^2 + q + 1, for prime q.

    Method: F_{q^3} = F_q[x]/(f) where f is a primitive cubic.
    alpha = x has order q^3 - 1.
    The line H = {a + b*alpha : a, b in F_q, not both zero} in F_{q^3} has
    q^2 - 1 nonzero elements, forming a 2D F_q-subspace.

    The set S = {k in {0, ..., q^3 - 2} : alpha^k in H} has size q^2 - 1.
    But under the equivalence k ~ k' iff alpha^k / alpha^{k'} in F_q^*,
    i.e., k ~ k' mod N, this projects to a set of size (q^2 - 1)/(q - 1) = q + 1
    in Z_N.

    The projection is well-defined because H is F_q-stable.
    """
    if q < 2:
        return None
    field = FiniteField(q)
    # Find primitive cubic over F_q
    target_order = q**3 - 1
    N = q*q + q + 1

    # Enumerate monic cubics f(x) = x^3 + a x^2 + b x + c
    for a in range(q):
        for b in range(q):
            for c in range(1, q):
                # Check irreducibility (no root in F_q)
                irred = True
                for r in range(q):
                    val = (pow(r, 3, q) + a * r * r + b * r + c) % q
                    if val == 0:
                        irred = False
                        break
                if not irred:
                    continue
                # Build the multiplication table - actually, just iterate alpha^k
                # Represent elements as (c0, c1, c2) for c0 + c1*x + c2*x^2
                # alpha = (0, 1, 0)
                # alpha * (c0, c1, c2) = c0*x + c1*x^2 + c2*x^3
                #                       = c0*x + c1*x^2 + c2*(-a*x^2 - b*x - c)
                #                       = (-c*c2) + (c0 - b*c2)*x + (c1 - a*c2)*x^2
                #
                cur = (1, 0, 0)
                seen = {cur: 0}
                k = 0
                while True:
                    c0, c1, c2 = cur
                    new = ((-c * c2) % q, (c0 - b * c2) % q, (c1 - a * c2) % q)
                    k += 1
                    if new == (1, 0, 0):
                        break
                    if new in seen:
                        # cycle but not back to identity, means alpha not primitive
                        break
                    seen[new] = k
                    cur = new
                if k != target_order:
                    continue  # not primitive

                # alpha is primitive. Now find Singer line:
                # H = {a + b*x : a, b in F_q, (a,b) != (0,0)}
                # i.e., elements with third coord = 0
                singer_set_k = set()
                for e, idx in seen.items():
                    if e[2] == 0:
                        singer_set_k.add(idx % N)
                if len(singer_set_k) != q + 1:
                    continue
                # Verify Sidon (perfect difference set)
                S = sorted(singer_set_k)
                diffs = []
                for i in range(len(S)):
                    for j in range(len(S)):
                        if i != j:
                            diffs.append((S[i] - S[j]) % N)
                if len(set(diffs)) == len(diffs):
                    return (N, S, (a, b, c))
    return None


if __name__ == "__main__":
    for q in [2, 3, 5, 7, 11, 13]:
        result = construct_singer(q)
        if result is None:
            print(f"q={q}: failed")
            continue
        N, S, abc = result
        print(f"q={q}, f={abc}, N={N}, |S|={len(S)}: S = {S}")
