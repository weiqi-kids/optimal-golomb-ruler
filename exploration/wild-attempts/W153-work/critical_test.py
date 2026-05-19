"""
W153 CRITICAL test: N = 111 = 10^2 + 10 + 1, but q=10 NOT prime power, so PDS DNE.
Yet PDS counting bound says k=11 (since 11*10=110=N-1).
Does max|S| = 11 anyway, or does it drop to 10?

If max|S| = 10, then PDS-saturation is real: only PDS-admissible N achieve PDS bound.
If max|S| = 11 somehow... but Bruck-Ryser-Chowla says no (n,11,1)-design exists w/o prime power.
"""

import math, sys, time

def max_sidon_smart(N, time_budget=200.0):
    t0 = time.time()
    best = [1, (0,)]
    pds_b = int((1 + math.isqrt(4*N - 3)) // 2)

    def expand(S, used, candidates):
        if time.time() - t0 > time_budget:
            return True
        if len(S) > best[0]:
            best[0] = len(S)
            best[1] = tuple(S)
            sys.stdout.write(f"  best so far |S|={len(S)}: {best[1]}\n")
            sys.stdout.flush()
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

for N in [111]:
    print(f"=== N = {N} (q=10, NOT prime power, PDS impossible by Bruck-Ryser-Chowla)")
    print(f"  PDS_b = floor((1+sqrt(4N-3))/2) = floor({(1+math.sqrt(4*N-3))/2:.3f}) = {int((1+math.isqrt(4*N-3))//2)}")
    print(f"  sqrt(N) = {math.sqrt(N):.3f}")
    t0 = time.time()
    k, S = max_sidon_smart(N, time_budget=180.0)
    print(f"  max |S| = {k} in {time.time()-t0:.1f}s")
    print(f"  S = {S}")
