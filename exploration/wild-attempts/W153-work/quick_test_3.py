"""
W153 quick test 3: larger N to find when modular Sidon max < PDS_b (the
|S|(|S|-1) ≤ N-1 bound), i.e., when does non-PDS-admissible N start to fall short?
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

# At N = 110 (between 91 and 133), is max|S| = floor((1+sqrt(437))/2) = 10? Or 11?
# PDS_b for N=110: (1 + sqrt(437))/2 = (1 + 20.9)/2 ≈ 10.95, floor = 10
# Singer at q=10 doesn't exist (10 not prime power)
# So at N=110, PDS doesn't exist. Does max|S| = 10?

# Key test: find N where PDS doesn't exist AND max|S| < 10
# A truly tight PDS-saturation: max|S| achieves PDS_b iff PDS exists.

# In modular case, max|S| = q+1 = floor((1+sqrt(4N-3))/2) only achievable if PDS exists.
# But PDS exists iff N admits (v,k,lambda) design with v=N, k=q+1, lambda=1.

# Theorem (Hall et al): A perfect difference set (v,k,1) exists iff k = q+1, v = q^2+q+1 with q prime power.
# So PDS_b is reached only at Singer-admissible N.
# Sub-PDS bound: at non-Singer-admissible N, max|S| = floor((1+sqrt(4N-3))/2) - 1 ?

# We've seen this NOT happen for small N up to 79. Let's check larger.

print("Test larger N to find gap")
print(f"{'N':>4} {'q':>3} {'PDS_b':>5} {'maxS':>5} {'gap':>4}")
for N in [80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130]:
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)
    q = pds_admissible(N)
    t0 = time.time()
    k, S = max_sidon_smart(N, time_budget=30.0)
    dt = time.time() - t0
    gap = pds_b - k
    flag = " GAP!" if gap > 0 else ""
    print(f"{N:>4} {str(q) if q else '-':>3} {pds_b:>5} {k:>5} {gap:>4}  ({dt:.2f}s){flag}")
    sys.stdout.flush()
