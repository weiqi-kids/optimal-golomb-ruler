"""
Final correct enumeration: unordered Sidon check.

S subset of Z/N is Sidon iff all canonical diffs min(d, N-d) distinct.

Modular Sidon bound:
  |S|(|S|-1)/2 <= floor(N/2).
  N odd:   |S|(|S|-1)/2 <= (N-1)/2, so |S|(|S|-1) <= N-1.
  N even:  |S|(|S|-1)/2 <= N/2,     so |S|(|S|-1) <= N.

So:
  k_max = floor((1 + sqrt(1 + 4*M))/2) where M = N-1 (odd) or N (even).
"""
import math, sys, time
from itertools import combinations

def is_sidon_mod(S, N):
    """Sidon mod N: unordered canonical diffs distinct."""
    canons = set()
    for a, b in combinations(S, 2):
        d = (b - a) % N
        c = min(d, N - d)
        if c == 0:
            return False, 0
        if c in canons:
            return False, c
        canons.add(c)
    return True, None

def pds_bound_unordered(N):
    """Max |S| with |S|(|S|-1)/2 <= floor(N/2)."""
    M = 2 * (N // 2)  # if N even, M=N; if odd, M=N-1
    # |S|(|S|-1) <= M => |S| <= (1+sqrt(1+4M))/2
    k = int((1 + math.isqrt(1 + 4*M)) // 2)
    return k

def max_sidon(N, time_budget=120.0):
    """Max |S| Sidon in Z/N. Backtracking with correct unordered check."""
    t0 = time.time()
    best = [1, (0,)]
    k_max = pds_bound_unordered(N)

    def expand(S, canons, candidates):
        if time.time() - t0 > time_budget:
            return True
        if len(S) > best[0]:
            best[0] = len(S)
            best[1] = tuple(S)
        if best[0] >= k_max:
            return False
        if len(S) + len(candidates) < best[0] + 1:
            return False
        for i, c in enumerate(candidates):
            if time.time() - t0 > time_budget:
                return True
            # adding c: new canonical diffs for each s in S
            new_canons = set()
            ok = True
            for s in S:
                d = (c - s) % N
                if d == 0:
                    ok = False
                    break
                cn = min(d, N - d)
                if cn in canons or cn in new_canons:
                    ok = False
                    break
                new_canons.add(cn)
            if not ok:
                continue
            c2 = canons | new_canons
            S2 = S + [c]
            cand2 = []
            for x in candidates[i+1:]:
                bad = False
                seen = set()
                for s in S2:
                    d = (x - s) % N
                    if d == 0:
                        bad = True
                        break
                    cn = min(d, N - d)
                    if cn in c2 or cn in seen:
                        bad = True
                        break
                    seen.add(cn)
                if not bad:
                    cand2.append(x)
            if expand(S2, c2, cand2):
                return True
        return False

    expand([0], set(), list(range(1, N)))
    return best[0], best[1]

def pds_admissible(N):
    for q in range(2, int(math.isqrt(N)) + 2):
        if q*q + q + 1 == N:
            return q
    return None

def is_prime_power(q):
    if q < 2:
        return False
    p = 2
    while p * p <= q:
        if q % p == 0:
            while q % p == 0: q //= p
            return q == 1
        p += 1
    return q > 1

# Test
print(f"{'N':>4} {'q':>3} {'admis':>6} {'sqrt':>7} {'PDS_b':>5} {'maxS':>5} {'gap':>4} {'time':>7}")
print("-" * 60)
for N in range(7, 121):
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = pds_bound_unordered(N)
    t0 = time.time()
    k, S = max_sidon(N, time_budget=60.0)
    dt = time.time() - t0
    ok, dup = is_sidon_mod(S, N)
    if not ok:
        print(f"!!!FAIL N={N} S={S} dup={dup}")
        continue
    gap = pds_b - k
    flag = " GAP" if gap > 0 else ""
    if admis or gap > 0 or (q is not None) or N <= 50 or N % 10 == 0:
        print(f"{N:>4} {(str(q) if q else '-'):>3} {str(admis):>6} {math.sqrt(N):>7.3f} {pds_b:>5} {k:>5} {gap:>4} {dt:>7.2f}{flag}")
    sys.stdout.flush()
