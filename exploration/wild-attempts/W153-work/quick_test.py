"""
W153 quick test: compute max Sidon |S| in Z/N for select N values.

Key Qs:
1. At N NOT Singer-admissible, can |S| still hit PDS_bound = floor((1+sqrt(4N-3))/2)?
2. If gap > 0 at most non-PDS-admissible N, this confirms PDS gives a real ceiling.
3. If max |S| stays = PDS_bound at all N, that suggests PDS-saturation is just sqrt(N) ceiling.

Print incrementally.
"""

import math, sys, time
from itertools import combinations

def is_sidon_mod(S, N):
    diffs = set()
    L = list(S)
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            d = (L[j] - L[i]) % N
            if d in diffs or (N - d) in diffs:
                return False
            diffs.add(d)
            diffs.add((N - d) % N)
    return True

def max_sidon_smart(N, time_budget=30.0):
    """Backtracking: max |S| Sidon in Z/N, with S ∋ 0."""
    t0 = time.time()
    best = [1, (0,)]
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)

    def expand(S, used, candidates):
        if time.time() - t0 > time_budget:
            return True
        if len(S) > best[0]:
            best[0] = len(S)
            best[1] = tuple(S)
            sys.stdout.write(f"  [N={N}] new best |S|={len(S)}: {S}\n")
            sys.stdout.flush()
        if best[0] >= pds_b:
            return False
        # upper bound pruning
        if len(S) + len(candidates) < best[0] + 1:
            return False
        for i, c in enumerate(candidates):
            if time.time() - t0 > time_budget:
                return True
            new_diffs = set()
            ok = True
            for s in S:
                d = (c - s) % N
                if d in used:
                    ok = False
                    break
                new_diffs.add(d)
                new_diffs.add((N - d) % N)
            if not ok:
                continue
            u2 = used | new_diffs
            S2 = S + [c]
            cand2 = []
            for x in candidates[i+1:]:
                bad = False
                for s in S2:
                    d = (x - s) % N
                    if d in u2:
                        bad = True
                        break
                if not bad:
                    cand2.append(x)
            if expand(S2, u2, cand2):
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

# Test selected N values
test_N = [7, 13, 21, 31, 43, 57, 73, 91]  # Singer-admissible
test_N += [11, 15, 23, 35, 47, 65]  # non-Singer-admissible (small)
test_N.sort()

print(f"{'N':>4} {'q':>3} {'admis':>6} {'sqrt':>7} {'PDS_b':>5} {'maxS':>5} {'gap':>4} {'time':>6}")
print("-" * 50)
for N in test_N:
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)
    t0 = time.time()
    sys.stdout.write(f"  starting N={N} ...\n")
    sys.stdout.flush()
    k, S = max_sidon_smart(N, time_budget=20.0)
    dt = time.time() - t0
    gap = pds_b - k
    qstr = str(q) if q else "-"
    print(f"{N:>4} {qstr:>3} {str(admis):>6} {math.sqrt(N):>7.3f} {pds_b:>5} {k:>5} {gap:>4} {dt:>6.2f}")
    sys.stdout.flush()
