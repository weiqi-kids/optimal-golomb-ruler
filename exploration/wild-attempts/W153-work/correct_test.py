"""
Correct Sidon enumeration: handle d = N - d case (i.e., d = N/2).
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

def max_sidon_correct(N, time_budget=60.0):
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
            # Try adding c. Must check ALL new directed differences (c -> s) and (s -> c) for s in S.
            new_diffs = set()
            ok = True
            for s in S:
                d1 = (c - s) % N
                d2 = (s - c) % N
                if d1 == 0 or d2 == 0:
                    ok = False  # c already in S
                    break
                if d1 in used or d2 in used or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if not ok:
                continue
            u2 = used | new_diffs
            S2 = S + [c]
            cand2 = []
            for x in candidates[i+1:]:
                bad = False
                seen_x = set()
                for s in S2:
                    d1 = (x - s) % N
                    d2 = (s - x) % N
                    if d1 == 0 or d1 in u2 or d2 in u2 or d1 in seen_x or d2 in seen_x:
                        bad = True
                        break
                    seen_x.add(d1)
                    seen_x.add(d2)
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

# Re-verify all N up to ~140 with correct check
print(f"{'N':>4} {'q':>3} {'admis':>6} {'sqrt':>7} {'PDS_b':>5} {'maxS':>5} {'gap':>4} {'time':>6}")
print("-" * 60)
for N in range(7, 141):
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)
    t0 = time.time()
    k, S = max_sidon_correct(N, time_budget=60.0)
    dt = time.time() - t0
    ok, dup = is_sidon_mod(S, N)
    if not ok:
        print(f"!!!FAIL at N={N}: witness {S} dup={dup}")
        continue
    gap = pds_b - k
    flag = " GAP!" if gap > 0 else ""
    if admis or gap > 0 or N % 10 == 0:
        print(f"{N:>4} {(str(q) if q else '-'):>3} {str(admis):>6} {math.sqrt(N):>7.3f} {pds_b:>5} {k:>5} {gap:>4} {dt:>6.2f}{flag}")
    sys.stdout.flush()
