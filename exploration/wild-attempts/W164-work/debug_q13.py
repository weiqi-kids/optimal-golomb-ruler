"""Debug Singer for q=13."""

p = 13
q = 13
N = 183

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

print("Factors of q^3 - 1 =", q**3 - 1, ":", factor(q**3 - 1))
print("N =", N)
print("N divides q^3 - 1?", (q**3 - 1) % N == 0, "quotient:", (q**3 - 1) // N)

# We need x primitive in F_q[x]/(f). Then h = x^(q-1) has order N.
# Test cubic x^3 - 2 over F_13.
# Discriminant: -27*c^2 + ... need to test irreducibility.

def is_irred_cubic(a, b, c, p):
    # f = x^3 + a x^2 + b x + c. Irreducible iff no root.
    for t in range(p):
        if (t**3 + a*t*t + b*t + c) % p == 0:
            return False
    return True

def poly_mult_factory(a, b, c, p):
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
    return poly_mult

def poly_pow_factory(poly_mult):
    def poly_pow(base, exp):
        result = [1, 0, 0]
        cur = base[:]
        while exp:
            if exp & 1:
                result = poly_mult(result, cur)
            cur = poly_mult(cur, cur)
            exp >>= 1
        return result
    return poly_pow

# Search for primitive cubic with x primitive
order = q**3 - 1
primes = factor(order)
print("Prime factors of q^3-1:", primes)

found = []
for a in range(p):
    for b in range(p):
        for c in range(1, p):
            if not is_irred_cubic(a, b, c, p):
                continue
            poly_mult = poly_mult_factory(a, b, c, p)
            poly_pow = poly_pow_factory(poly_mult)
            x_poly = [0, 1, 0]
            primitive = True
            for r in primes:
                e = order // r
                pw = poly_pow(x_poly, e)
                if pw == [1, 0, 0]:
                    primitive = False
                    break
            if primitive:
                # Verify order is exactly q^3 - 1
                full = poly_pow(x_poly, order)
                assert full == [1, 0, 0]
                found.append((a, b, c))
                if len(found) >= 3:
                    break
        if len(found) >= 3:
            break
    if len(found) >= 3:
        break

print(f"Found primitive cubics: {found}")

# For each, compute h = x^(q-1) and enumerate hyperplane Singer set
for (a, b, c) in found:
    poly_mult = poly_mult_factory(a, b, c, p)
    poly_pow = poly_pow_factory(poly_mult)
    x_poly = [0, 1, 0]
    h = poly_pow(x_poly, q - 1)
    print(f"\nCubic x^3 + {a}x^2 + {b}x + {c}: h = {h}")

    # Try general hyperplanes: alpha v0 + beta v1 + gamma v2 = 0 (up to scaling)
    sizes_seen = {}
    for alpha in range(p):
        for beta in range(p):
            for gamma in range(p):
                if alpha == 0 and beta == 0 and gamma == 0:
                    continue
                cur = [1, 0, 0]
                S = []
                for j in range(N):
                    if (alpha*cur[0] + beta*cur[1] + gamma*cur[2]) % p == 0:
                        S.append(j)
                    cur = poly_mult(cur, h)
                sizes_seen.setdefault(len(S), (alpha, beta, gamma, S))
    print(f"  Hyperplane sizes seen: {sorted(sizes_seen.keys())}")
    if (q+1) in sizes_seen:
        print(f"  Found size {q+1}: hp={sizes_seen[q+1][:3]}, S={sizes_seen[q+1][3]}")
