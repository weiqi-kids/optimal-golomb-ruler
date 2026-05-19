"""
Run quick_test_2's max_sidon_smart on N=43 and verify result.
"""

import math, sys, time

def is_sidon_mod(S, N):
    """Verify Sidon mod N."""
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
            # VERIFY!
            ok, dup = is_sidon_mod(S, N)
            if not ok:
                print(f"!!! FALSE Sidon at S={S}, dup diff = {dup}")
                sys.exit(1)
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

N = 43
k, S = max_sidon_smart(N, time_budget=60.0)
print(f"N={N}: max |S| = {k}, S = {S}")
ok, dup = is_sidon_mod(S, N)
print(f"  Sidon verified: {ok}", "" if ok else f" dup={dup}")
