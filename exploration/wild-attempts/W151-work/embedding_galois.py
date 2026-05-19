"""
Try: for integer Sidon S \subset [1, M], find the smallest N s.t. S embeds
in Z_N as a Sidon set (which is trivially N = 2*max(S) + 1). Then compute
the multiplier group of S in this canonical embedding.

Question: does G_emb(S) = |multiplier group of S in Z_N for canonical N|
separate the Bose-Chowla / Singer-projected sets from random integer Sidon?

Also: try Bose-Chowla integer projection: Singer gives a cyclic Sidon in Z_N;
its IMAGE in Z (taking smallest representative) is an integer Sidon. Compute
G_emb for that.
"""

import math
from collections import Counter
import random

def multiplier_group_cyclic(N, S):
    S_set = set(s % N for s in S)
    mults = []
    for a in range(1, N):
        if math.gcd(a, N) != 1:
            continue
        aS = set((a * s) % N for s in S)
        x0 = min(aS)
        for s0 in S_set:
            b = (s0 - x0) % N
            shifted = set((y + b) % N for y in aS)
            if shifted == S_set:
                mults.append((a, b))
                break
    return mults

def random_integer_sidon(k, max_val, seed=0, max_trials=500):
    random.seed(seed)
    for trial in range(max_trials):
        avail = list(range(max_val + 1))
        random.shuffle(avail)
        S = []
        diffs = set()
        for x in avail:
            ok = True
            new_diffs = set()
            for y in S:
                d = abs(x - y)
                if d in diffs or d in new_diffs:
                    ok = False
                    break
                new_diffs.add(d)
            if ok:
                S.append(x)
                diffs |= new_diffs
                if len(S) == k:
                    return sorted(S)
    return None

def smallest_N_embedding(S):
    """Smallest N such that S \subset Z_N is still Sidon."""
    # S is integer Sidon, so reductions mod N might create collisions.
    # Find smallest N with no collision.
    max_d = max(S) - min(S)
    for N in range(2 * max_d, 2 * max_d + 100):
        S_mod = [s % N for s in S]
        if len(set(S_mod)) < len(S):
            continue
        S_set = set(S_mod)
        diffs = set()
        ok = True
        for i in range(len(S_mod)):
            for j in range(i+1, len(S_mod)):
                d = (S_mod[i] - S_mod[j]) % N
                if d == 0 or d in diffs or (N - d) in diffs:
                    ok = False; break
                diffs.add(d)
                diffs.add((N - d) % N)
            if not ok: break
        if ok:
            return N
    return None

def G_embedded(S, N_range=None):
    """Maximum |M(S mod N)| over a range of moduli where S is Sidon in Z_N."""
    if not S:
        return 0
    if N_range is None:
        max_d = max(S) - min(S)
        N_range = (2 * max_d + 1, 4 * max_d)
    best_G = 1
    best_N = None
    for N in range(*N_range):
        S_mod = sorted(s % N for s in S)
        if len(set(S_mod)) < len(S): continue
        # Check Sidon
        diffs = set()
        ok = True
        for i in range(len(S_mod)):
            for j in range(len(S_mod)):
                if i != j:
                    d = (S_mod[i] - S_mod[j]) % N
                    if d in diffs:
                        ok = False; break
                    diffs.add(d)
            if not ok: break
        if not ok: continue
        mults = multiplier_group_cyclic(N, S_mod)
        if len(mults) > best_G:
            best_G = len(mults)
            best_N = N
    return best_G, best_N

# Singer projection to integer
print("="*72)
print("Singer Sidon projected to integer: G_emb")
print("="*72)
from singer_robust import construct_singer
for q in [3, 5, 7, 11]:
    res = construct_singer(q)
    if res is None: continue
    N, S, _ = res
    # S already integer in [0, N-1]
    print(f"\nq={q}, N={N}, S = {S}")
    mults = multiplier_group_cyclic(N, S)
    print(f"  In Z_{N}: G = {len(mults)}")
    g_emb, best_N = G_embedded(S)
    print(f"  G_embedded (range {2*max(S)}..{4*max(S)}): {g_emb} at N={best_N}")

print()
print("="*72)
print("Random integer Sidon: G_emb")
print("="*72)
for k in [4, 5, 6, 7, 8, 9, 10]:
    max_val = k*k + 5
    g_values = []
    for seed in range(20):
        S = random_integer_sidon(k, max_val, seed=seed)
        if S is None: continue
        g_emb, _ = G_embedded(S, N_range=(max(S)+1, 3*max(S)))
        g_values.append(g_emb)
    print(f"  k={k}: {len(g_values)} sets, G_emb dist: {Counter(g_values)}")
