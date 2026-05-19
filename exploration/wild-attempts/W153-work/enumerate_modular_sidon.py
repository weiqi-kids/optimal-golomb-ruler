"""
W153: enumerate maximum Sidon sets in Z/N for various N (Singer-admissible vs not).

Goal: investigate whether non-Singer-admissible N allow max |S| with size
matching sqrt(N) + O(1) — i.e., whether PDS-saturation is restricted to
Singer-admissible N or is genuinely the ceiling for all N.

Output:
- For each N in [7, 60], the max Sidon set size in Z/N (modular case).
- Compare to floor((1 + sqrt(4N-3))/2) (PDS upper bound).
- Distinguish Singer-admissible (q^2+q+1) from generic.
"""

from itertools import combinations
import math

def is_sidon_mod(S, N):
    """Check S subset of Z/N is Sidon (all nonzero differences distinct)."""
    diffs = set()
    L = sorted(S)
    for i in range(len(L)):
        for j in range(len(L)):
            if i == j:
                continue
            d = (L[i] - L[j]) % N
            if d in diffs:
                return False
            diffs.add(d)
    return True

def max_sidon_mod(N, time_budget=2.0):
    """Brute force max |S| Sidon in Z/N. For small N only."""
    import time
    t0 = time.time()
    # PDS bound: |S|(|S|-1) <= N - 1 => |S| <= (1 + sqrt(4N-3))/2
    k_max = int((1 + math.isqrt(4*N - 3)) // 2) + 1
    best = 1
    for k in range(k_max, 1, -1):
        if time.time() - t0 > time_budget:
            return ("timeout", best, None)
        # try all k-subsets containing 0 (WLOG by translation)
        for combo in combinations(range(1, N), k - 1):
            S = (0,) + combo
            if is_sidon_mod(S, N):
                return ("found", k, S)
            if time.time() - t0 > time_budget:
                return ("timeout", best, None)
    return ("none", best, None)

def pds_admissible(N):
    """Return q if N = q^2 + q + 1 for some prime power q, else None."""
    for q in range(2, int(math.isqrt(N)) + 2):
        if q*q + q + 1 == N:
            # check prime power
            return q
    return None

def is_prime_power(q):
    if q < 2:
        return False
    for p in range(2, int(math.isqrt(q)) + 1):
        if q % p == 0:
            n = q
            while n % p == 0:
                n //= p
            return n == 1
    return True  # q itself prime

print(f"{'N':>3} {'q?':>4} {'PDS_admis':>10} {'PDS_bound':>10} {'max|S|':>7} {'gap':>5}")
print("-" * 50)
for N in range(7, 51):
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = (1 + math.isqrt(4*N - 3)) // 2
    pds_exact = (1 + (4*N - 3)**0.5) / 2
    status, k, S = max_sidon_mod(N, time_budget=5.0)
    gap = pds_b - k if status == "found" else -1
    qstr = str(q) if q else "-"
    print(f"{N:>3} {qstr:>4} {str(admis):>10} {pds_b:>10} {k:>7} {gap:>5} [{status}]")
