"""
W153 quick test 2: focus on non-PDS-admissible N to test if max |S| matches PDS bound.
"""

import math, sys, time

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

# Now examine carefully: at which N is max|S| < PDS_b?
# Key Qs:
# - W113 says modular max = PDS_b iff N = q^2+q+1 (PDS-admissible)
# - But computational shows many non-PDS-admissible N also achieve PDS_b — why?
# - Because PDS_b is the |S|(|S|-1) ≤ N-1 bound, weaker than tight PDS.
# - PDS-saturation in W149 sense means: |S|(|S|-1) = N-1 exactly.

print("Looking for the gap pattern - non-PDS-admissible N where max|S| < PDS_b")
print(f"{'N':>4} {'q':>3} {'admis':>6} {'sqrt':>7} {'PDS_b':>5} {'maxS':>5} {'gap':>4}")
print("-" * 50)
# Singer-admissible N: 7, 13, 21, 31, 43, 57, 73, 91, 111, 133, ...
# All N in between
for N in range(7, 80):
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)
    k, S = max_sidon_smart(N, time_budget=10.0)
    gap = pds_b - k
    if gap > 0:
        print(f"{N:>4} {(str(q) if q else '-'):>3} {str(admis):>6} {math.sqrt(N):>7.3f} {pds_b:>5} {k:>5} {gap:>4} GAP!")
    else:
        print(f"{N:>4} {(str(q) if q else '-'):>3} {str(admis):>6} {math.sqrt(N):>7.3f} {pds_b:>5} {k:>5} {gap:>4}")
    sys.stdout.flush()
