"""
Fixed Sidon enumeration. Check within-c collisions also.
"""

import math, sys, time

def is_sidon_mod(S, N):
    diffs = set()
    for i in range(len(S)):
        for j in range(len(S)):
            if i == j: continue
            d = (S[i] - S[j]) % N
            if d in diffs:
                return False, d
            diffs.add(d)
    return True, None

def max_sidon_smart(N, time_budget=30.0):
    t0 = time.time()
    best = [1, (0,)]
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)

    def expand(S, used, candidates):
        if time.time() - t0 > time_budget:
            return True
        if len(S) > best[0]:
            best[0] = len(S)
            best[1] = tuple(S)
        if best[0] >= pds_b:
            return False
        if len(S) + len(candidates) < best[0] + 1:
            return False
        for i, c in enumerate(candidates):
            if time.time() - t0 > time_budget:
                return True
            # Check ALL pairs: c-s1 must be distinct AND c-s1 ≠ N-(c-s2), i.e., 2c ≠ s1+s2.
            # Equivalent: check that c paired with every s in S adds new diffs distinct
            # from each other AND distinct from used.
            new_diffs = set()
            ok = True
            for s in S:
                d = (c - s) % N
                rd = (N - d) % N
                if d in used or d in new_diffs or rd in new_diffs:
                    ok = False
                    break
                new_diffs.add(d)
                new_diffs.add(rd)
            if not ok:
                continue
            u2 = used | new_diffs
            S2 = S + [c]
            cand2 = []
            for x in candidates[i+1:]:
                bad = False
                seen_x = set()
                for s in S2:
                    d = (x - s) % N
                    rd = (N - d) % N
                    if d in u2 or d in seen_x or rd in seen_x:
                        bad = True
                        break
                    seen_x.add(d)
                    seen_x.add(rd)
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

# Run on all N up to ~120
print(f"{'N':>4} {'q':>3} {'admis':>6} {'sqrt':>7} {'PDS_b':>5} {'maxS':>5} {'gap':>4} {'time':>6}")
print("-" * 60)
for N in range(7, 121):
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)
    t0 = time.time()
    k, S = max_sidon_smart(N, time_budget=60.0)
    dt = time.time() - t0
    ok, dup = is_sidon_mod(S, N)
    if not ok:
        print(f"!!!FAIL at N={N}, witness {S} has dup {dup}")
        continue
    gap = pds_b - k
    flag = " GAP!" if gap > 0 else ""
    print(f"{N:>4} {(str(q) if q else '-'):>3} {str(admis):>6} {math.sqrt(N):>7.3f} {pds_b:>5} {k:>5} {gap:>4} {dt:>6.2f}{flag}")
    sys.stdout.flush()
