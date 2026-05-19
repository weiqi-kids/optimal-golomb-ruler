"""
W153 v2: smarter modular Sidon max-size search using backtracking with pruning.
"""

import math
import time

def max_sidon_mod_backtrack(N, target_k=None, time_budget=20.0):
    """Backtracking to find max Sidon subset of Z/N. Fix 0 in S."""
    t0 = time.time()
    # Upper bound by PDS counting
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2) + 1
    if target_k is None:
        target_k = pds_b
    best = [0, None]  # [size, set]

    def search(S, used_diffs, candidates):
        if time.time() - t0 > time_budget:
            return True  # signal timeout
        # symmetry: candidate list already restricted to values > max(S)
        # but with modular wrap; just keep candidates increasing
        if len(S) > best[0]:
            best[0] = len(S)
            best[1] = tuple(S)
        if best[0] >= target_k:
            return False
        # branch
        for i, c in enumerate(candidates):
            if time.time() - t0 > time_budget:
                return True
            # new differences from adding c
            new_diffs = set()
            ok = True
            for s in S:
                d1 = (c - s) % N
                d2 = (s - c) % N
                if d1 in used_diffs or d2 in used_diffs or d1 in new_diffs or d2 in new_diffs:
                    ok = False
                    break
                new_diffs.add(d1)
                new_diffs.add(d2)
            if not ok:
                continue
            # filter candidates to those still compatible with S ∪ {c}
            S2 = S + [c]
            ud2 = used_diffs | new_diffs
            cand2 = []
            for x in candidates[i+1:]:
                bad = False
                for s in S2:
                    d1 = (x - s) % N
                    d2 = (s - x) % N
                    if d1 in ud2 or d2 in ud2:
                        bad = True
                        break
                if not bad:
                    cand2.append(x)
            # prune by upper bound
            if len(S2) + len(cand2) >= best[0] + 1:
                if search(S2, ud2, cand2):
                    return True
        return False

    initial_cands = list(range(1, N))
    timed_out = search([0], set(), initial_cands)
    return ("timeout" if timed_out else "complete", best[0], best[1])

def pds_admissible(N):
    for q in range(2, int(math.isqrt(N)) + 2):
        if q*q + q + 1 == N:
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
    return True

print(f"{'N':>4} {'q?':>4} {'admis':>6} {'sqrt(N)':>8} {'PDS_b':>5} {'max|S|':>7} {'gap':>4} {'time(s)':>7}")
print("-" * 60)
results = []
for N in list(range(7, 95)) + [105, 133]:
    q = pds_admissible(N)
    admis = q is not None and is_prime_power(q)
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)
    t0 = time.time()
    status, k, S = max_sidon_mod_backtrack(N, time_budget=15.0)
    dt = time.time() - t0
    gap = pds_b - k
    qstr = str(q) if q else "-"
    print(f"{N:>4} {qstr:>4} {str(admis):>6} {math.sqrt(N):>8.3f} {pds_b:>5} {k:>7} {gap:>4} {dt:>7.2f} {'[T]' if status=='timeout' else ''}")
    results.append((N, admis, pds_b, k, gap))
